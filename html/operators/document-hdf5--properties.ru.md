# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39436) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-properties"></a>
## Параметры доступа и хранения

Property list настраивает создание, доступ и передачу данных. Выбирают нужный класс списка, задают параметры и передают его соответствующей операции; chunk, фильтры и cache относятся к разным аспектам хранения.

### Последовательные таблицы записей

| Аргументы | Назначение и использование |
| --- | --- |
| `table_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `table_id`, `nrecords`, `data`, `pt_index`, `chunk_size`, `start`, `buff`, `bufflen` | Packet table, начальная запись и число записей для передачи. Буфер содержит записи, chunk_size и compression настраивают хранение при создании. |

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L55518)

  ---------------------------------------------------------- Функция H5PTappend() записывает packet `nrecords` в конец таблицы packet, указанной `table_id.` `data` , и представляет собой buffer, содержащий данные для записи. Для таблицы packet, содержащей packet фиксированной длины, эти данные должны относиться к datatype таблицы packet. Для таблицы packet переменной длины данные должны быть в форме структур #hvl_t.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L55518):**

  ```lm2
  document\hdf5\hdf5\H5PTappend(input_table_id input_nrecords input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-462)

  Источник: [H5PT.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L453) · [H5PTpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_835dbd6858c147e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L42926)

  -------------------------------------------------------------------------- H5PTclose() завершает доступ к таблице packet, указанной `table_id.`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L42926):**

  ```lm2
  document\hdf5\hdf5\H5PTclose(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-418)

  Источник: [H5PT.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L408) · [H5PTpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29d5ba0ef8a4076f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L49783)

  ------------------------------------------------------------------------- H5PTcreate() создает и открывает таблицу packet с именем dset_name, прикрепленную к object, указанному идентификатором `loc_id.`. Созданная таблица packet в конечном итоге должна быть закрыта с помощью H5PTclose().

  **Результат:** Возвращает идентификатор новой таблицы packet или
  #H5I_INVALID_HID при ошибке.

  Успех: таблица ID, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L49783):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate(input_loc_id input_dset_name input_dtype_id input_chunk_size input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-56)

  Источник: [H5PT.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L42) · [H5PTpublic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ceb8cce54449c46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L49804)

  Эту function можно удалить из таблицы packet в версии 1.8.19..

  **Результат:** Успех: таблица ID, Ошибка: отрицательный результат.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L49804):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_fl(input_loc_id input_dset_name input_dtype_id input_chunk_size input_compression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-169)

  Источник: [H5PT.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L153) · [H5PTpublic.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e512d6430de51e7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L42937)

  ------------------------------------------------------------------------- В каждой таблице packet хранится index packet "current", чтобы `get_next` мог перебирать packet по порядку. H5PTcreate_index() инициализирует index таблицы packet и должен вызываться перед использованием `get_next.`. index должен инициализироваться каждый раз, когда создается или открывается таблица packet; эта информация теряется при закрытии таблицы packet.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L42937):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_index(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-616)

  Источник: [H5PT.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L607) · [H5PTpublic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb2287b39ef6be12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L55554)

  ---------------------------------------------------------- При чтении packet переменной длины для их хранения автоматически выделяется memory, которую необходимо освободить. H5PTfree_vlen_buff() освобождает эту memory, и ее следует вызывать всякий раз, когда packet считываются из таблицы packet переменной длины.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL
  -2 , если memory была освобождена, но произошла другая ошибка.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L55554):**

  ```lm2
  document\hdf5\hdf5\H5PTfree_vlen_buff(input_table_id input_bufflen input_buff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-752)

  Источник: [H5PT.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L740) · [H5PTpublic.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a118c06844c68da0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L42970)

  ------------------------------------------------------------------------- H5PTget_dataset() возвращает идентификатор dataset, хранящего таблицу packet `table_id.`. Этот идентификатор dataset будет закрыт с помощью H5PTclose().

  **Результат:** Возвращает идентификатор dataset или H5I_INVALID_HID в случае ошибки.

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L42970):**

  ```lm2
  document\hdf5\hdf5\H5PTget_dataset(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-799)

  Источник: [H5PT.c:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L790) · [H5PTpublic.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_060ecd13586b5ad6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54042)

  ------------------------------------------------------------------------- Функция H5PTget_index() возвращает index текущей record pt_index для таблицы, идентифицированной `table_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54042):**

  ```lm2
  document\hdf5\hdf5\H5PTget_index(input_table_id input_pt_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-640)

  Источник: [H5PTpublic.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L485) · [H5PTpublic.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_39ffe14d22c7fb1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L55573)

  ------------------------------------------------------------------------- H5PTget_next() считывает packet `nrecords`, начиная с "current index", из таблицы packet, указанной `table_id.`. index таблицы packet устанавливается и сбрасывается с помощью H5PTset_index(), а H5PTcreate_index(). `data`  представляет собой buffer, в который должны помещаться данные. читать.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L55573):**

  ```lm2
  document\hdf5\hdf5\H5PTget_next(input_table_id input_nrecords input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-502)

  Источник: [H5PT.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L492) · [H5PTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0eb804ddb6982b62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54028)

  ------------------------------------------------------------------------- Функция H5PTget_num_packets() возвращает по ссылке количество packet в таблице packet, указанной `table_id.`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54028):**

  ```lm2
  document\hdf5\hdf5\H5PTget_num_packets(input_table_id input_nrecords)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-667)

  Источник: [H5PT.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L658) · [H5PTpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e5fbf7fddd529f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L42980)

  ------------------------------------------------------------------------- H5PTget_type() возвращает идентификатор datatype, используемый таблицей packet `table_id.`. Этот идентификатор datatype будет закрыт с помощью H5PTclose().

  **Результат:** Возвращает идентификатор datatype или H5I_INVALID_HID в случае ошибки.

  Успех: datatype ID, Ошибка: H5I_INVALID_HID.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L42980):**

  ```lm2
  document\hdf5\hdf5\H5PTget_type(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-824)

  Источник: [H5PT.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L815) · [H5PTpublic.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fd72b182cd3371e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L42946)

  -------------------------------------------------------------------------- H5PTis_valid() возвращает неотрицательное значение, если table_id соответствует открытой таблице packet, и возвращает отрицательное значение в противном случае.

  **Результат:** Возвращает неотрицательное значение, если `table_id` является допустимой таблицей packet, в противном случае возвращает отрицательное значение.

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L42946):**

  ```lm2
  document\hdf5\hdf5\H5PTis_valid(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-693)

  Источник: [H5PT.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L684) · [H5PTpublic.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_749dae7362c62e9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L42956)

  ---------------------------------------------------------- Функция H5PTis_varlen() возвращает 1 (TRUE) , если `table_id` представляет собой таблицу packet, содержащую record переменной длины. Он возвращает 0 (FALSE) , если `table_id` представляет собой таблицу packet, содержащую record фиксированной длины. Если `table_id` не является таблицей packet, возвращается отрицательное значение.

  **Результат:** Возвращает 1 для таблицы packet переменной длины, 0 для таблицы фиксированной длины или отрицательное значение в случае ошибки.

  Верно: 1, Ложь: 0, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L42956):**

  ```lm2
  document\hdf5\hdf5\H5PTis_varlen(input_table_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-712)

  Источник: [H5PT.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L702) · [H5PTpublic.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83aabe3eacfc255a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L47306)

  -------------------------------------------------------------------------- H5PTopen() открывает существующую таблицу packet в файле или группе, указанной `loc_id.` `dset_name`  — это имя таблицы packet и используется для ее идентификации в файле. Эта function используется для открытия как таблиц packet фиксированной длины, так и таблиц packet переменной длины. Таблица packet позже должна быть закрыта с помощью H5PTclose().

  **Результат:** Возвращает идентификатор таблицы packet или
  #H5I_INVALID_HID при ошибке.

  Успех: таблица ID, Ошибка: отрицательный результат.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L47306):**

  ```lm2
  document\hdf5\hdf5\H5PTopen(input_loc_id input_dset_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-271)

  Источник: [H5PT.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L261) · [H5PTpublic.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1013a9cb79f72a0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L51996)

  ------------------------------------------------------------------------- Функция H5PTread_packets() считывает packet `nrecords`, начиная с номера packet `start`, из таблицы packet, указанной table_id. `data` , — это buffer, в который должны считываться данные.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L51996):**

  ```lm2
  document\hdf5\hdf5\H5PTread_packets(input_table_id input_start input_nrecords input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-535)

  Источник: [H5PT.c:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PT.c#L526) · [H5PTpublic.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f8ca267378ebcfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L51788)

  ------------------------------------------------------------------------- В каждой таблице packet хранится index packet "current", чтобы `get_next` мог перебирать packet по порядку. H5PTset_index() устанавливает этот index так, чтобы он указывал на указанный пользователем packet (packet имеют нулевой index).

  **Результат:** \herr_t

  **Форма вызова [`H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L51788):**

  ```lm2
  document\hdf5\hdf5\H5PTset_index(input_table_id input_pt_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PT.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-628)

  Источник: [H5PTpublic.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L466) · [H5PTpublic.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5PTpublic.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d01a1fad9312396a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Выбор драйвера и параллельный доступ

| Аргументы | Назначение и использование |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI-коммуникатор/Info, режим I/O и настройки файлового драйвера. Get-варианты возвращают настройку через соответствующий результат, set-варианты получают её. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L42507)

  {doc} таблицы/fileDriverLists.dox supported_file_driver_table </div>

  **Результат:** Успех: низкоуровневый драйвер ID, который является тем же самым ID, который использовался, когда драйвер был установлен для списка свойств. Драйвер ID действителен только до тех пор, пока файл драйвера остается зарегистрированным.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L42507):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1462)

  Источник: [H5Pfapl.c:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1444) · [H5Ppublic.h:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3486)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_13872409af45d138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L53476)

  H5Pget_driver_config_str() извлекает строковое представление конфигурации для драйвера, установленного в данном FAPL. Возвращенную string можно использовать для настройки того же драйвера аналогичным образом.

  **Результат:** В случае успеха возвращает длину string конфигурации драйвера (не включая терминатор NUL). Возвращает отрицательный результат в случае неудачи.

  Длина string конфигурации драйвера в случае успеха (не включая терминатор NUL). Отрицательное значение в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L53476):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_config_str(input_fapl_id input_config_buf input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1620)

  Источник: [H5Pfapl.c:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1601) · [H5Ppublic.h:3556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be7378db9d6e36d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L42561)

  H5Pget_driver_info() возвращает pointer на информацию, специфичную для драйвера файла, для драйвера низкого уровня, связанного со списком свойств доступа к файлу или передачи данных `plist_id.`

  **Результат:** Возвращает pointer на structure, содержащую низкоуровневую информацию о драйвере. В противном случае возвращается NULL. NULL , который также возвращается, если не было зарегистрировано никаких свойств, специфичных для драйвера. В этом случае в stack не помещается никакая ошибка.

  Успех: Ptr для *некопированной* structure данных драйвера, если таковая имеется.

  Ошибка: NULL. Null также возвращается, если драйвер не зарегистрировал никаких свойств, специфичных для драйвера, хотя в этом случае в stack не помещается никакая ошибка.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L42561):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_info(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1534)

  Источник: [H5Pfapl.c:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1517) · [H5Ppublic.h:3516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3516)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04274cdf114a8d82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L52808)

  H5Pget_dxpl_mpio() запрашивает режим передачи данных, установленный в данный момент в списке свойств передачи данных `dxpl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L52808):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-584)

  Источник: [H5FDmpio.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L152) · [H5FDmpio.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_334a063f44fa0b03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L42190)

  ------------------------------------------------------------------------- function: H5Pget_elink_fapl

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L42190):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_fapl(input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1033)

  Источник: [H5Plapl.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1022) · [H5Ppublic.h:9437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_921d74ea0f5bc193).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L54690)

  H5Pget_fapl_core() запрашивает свойства драйвера #H5FD_CORE, установленные H5Pset_fapl_core().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L54690):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDcore.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-620)

  Источник: [H5FDcore.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L83) · [H5FDcore.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aa2c1d25dc8b274a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L54788)

  H5Pget_fapl_direct() извлекает необходимое memory alignment (alignment \p), размер блока файловой системы (`block_size`) и размер buffer копирования (`cbuf_size`) для драйвера прямого ввода-вывода #H5FD_DIRECT из списка свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L54788):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_direct(input_fapl_id input_boundary input_block_size input_cbuf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDdirect.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=ru#line-252)

  Источник: [H5FDdirect.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L99) · [H5FDdirect.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_55fe0032cc343e6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54101)

  H5Pget_fapl_family() возвращает список свойств доступа к файлу для использования с семейным драйвером. Эта информация возвращается через выходные parameter.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54101):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDfamily.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=ru#line-373)

  Источник: [H5FDfamily.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L89) · [H5FDfamily.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49ecb019a4f817c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L52683)

  H5Pget_fapl_hdfs() запрашивает свойства драйвера #H5FD_HDFS, установленные H5Pset_fapl_hdfs().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L52683):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_hdfs(input_fapl_id input_fa_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDhdfs.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=ru#line-610)

  Источник: [H5FDhdfs.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L123) · [H5FDhdfs.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33ea4a0b9e1bc21e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L52714)

  H5Pget_fapl_ioc() запрашивает указанный список свойств доступа к файлам для свойств драйвера #H5FD_IOC, установленных H5Pset_fapl_ioc(). Если драйвер #H5FD_IOC не установлен в списке свойств доступа к файлам, возвращается конфигурация по умолчанию. Приложение HDF5 может использовать эту функцию для ручной настройки драйвера #H5FD_IOC, вызывая H5Pget_fapl_ioc() для вновь созданного списка свойств доступа к файлам, корректируя значения по умолчанию, а затем вызывая H5Pset_fapl_ioc() с настроенной structure H5FD_ioc_config_t.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L52714):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ioc(input_fapl_id input_config_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDioc.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-360)

  Источник: [H5FDioc.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.c#L347) · [H5FDioc.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2681fd6bd430bea9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L52781)

  H5Pget_fapl_mirror() запрашивает свойства драйвера #H5FD_MIRROR, установленные H5Pset_fapl_mirror().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L52781):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mirror(input_fapl_id input_fa_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmirror.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=ru#line-1237)

  Источник: [H5FDmirror.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L85) · [H5FDmirror.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cc155812d86e124c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53234)

  Если в списке свойств доступа к файлу установлен драйвер #H5FD_MPIO, H5Pget_fapl_mpio() возвращает дубликаты сохраненного коммуникатора MPI и object Info через pointer `comm` и `info`, если эти значения не равны нулю.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53234):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-474)

  Источник: [H5FDmpio.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L103) · [H5FDmpio.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c36402371872c76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L52767)

  H5Pget_fapl_multi() возвращает информацию о списке свойств доступа к нескольким файлам.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L52767):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmulti.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-326)

  Источник: [H5FDmulti.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L166) · [H5FDmulti.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d240c1fee2ae0d17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L52824)

  ---------------------------------------------------------- H5Pget_fapl_onion() извлекает structure H5FD_onion_fapl_info_t из списка свойств доступа к файлу, установленного для лукового драйвера VFD.

  **Результат:** \herr_t

  Успех: неотрицательное значение (SUCCEED).
  Сбой: отрицательное значение (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L52824):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_onion(input_fapl_id input_fa_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDonion.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-271)

  Источник: [H5FDonion.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.c#L260) · [H5FDonion.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a2fed2090cb8f5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L52837)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L52837):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3(input_fapl_id input_fa_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-499)

  Источник: [H5FDros3.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L283) · [H5FDros3.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f307b3f5aae1e81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L54768)

  ------------------------------------------------------------------------- function: H5Pget_fapl_ros3_block_caching

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L54768):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1119)

  Источник: [H5FDros3.c:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L1109) · [H5FDros3.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee441543f190061c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L55626)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L55626):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_endpoint(input_fapl_id input_size input_endpoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-987)

  Источник: [H5FDros3.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L351) · [H5FDros3.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_092187cd51eebefc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L55640)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L55640):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_token(input_fapl_id input_size input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-626)

  Источник: [H5FDros3.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L313) · [H5FDros3.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f84ef2d6bb41b24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L52851)

  H5Pset_fapl_splitter() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера разделителя.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L52851):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDsplitter.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=ru#line-306)

  Источник: [H5FDsplitter.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L95) · [H5FDsplitter.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce2d07a07bb2b73c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L52877)

  H5Pget_fapl_subfiling() запрашивает указанный список свойств доступа к файлам для свойств драйвера #H5FD_SUBFILING, установленных H5Pset_fapl_subfiling(). Если драйвер #H5FD_SUBFILING не установлен в списке свойств доступа к файлам, возвращается конфигурация по умолчанию. Приложение HDF5 может использовать эту функцию для ручной настройки драйвера #H5FD_SUBFILING, вызывая H5Pget_fapl_subfiling() для вновь созданного списка свойств доступа к файлам, корректируя значения по умолчанию, а затем вызывая H5Pset_fapl_subfiling() с настроенной structure H5FD_subfiling_config_t.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L52877):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_subfiling(input_fapl_id input_config_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDsubfiling.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-524)

  Источник: [H5FDsubfiling.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.c#L513) · [H5FDsubfiling.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6123c3f1c12b3cd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L52540)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5Pset_dxpl_mpio(). Однако HDF5 иногда игнорирует этот запрос и вместо этого выполняет независимый ввод-вывод. Это свойство позволяет пользователю увидеть, какой тип ввода-вывода HDF5 фактически выполнялся. Используемое совместно с H5Pget_mpio_actual_io_mode(), это свойство позволяет пользователю точно определить, что сделал HDF5 при попытке коллективного ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L52540):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_chunk_opt_mode(input_plist_id input_actual_chunk_opt_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1899)

  Источник: [H5Ppublic.h:8403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8403) · [H5Ppublic.h:8434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e8d5eb7e81fa1363).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L52557)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5Pset_dxpl_mpio(). Однако HDF5 иногда игнорирует этот запрос и вместо этого выполняет независимый ввод-вывод. Это свойство позволяет пользователю увидеть, какой тип ввода-вывода HDF5 фактически выполнялся. Используемое в сочетании с H5Pget_mpio_actual_chunk_opt_mode(), это свойство позволяет пользователю точно определить, что HDF5 сделал при попытке коллективного ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L52557):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_io_mode(input_plist_id input_actual_io_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1931)

  Источник: [H5Ppublic.h:8436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8436) · [H5Ppublic.h:8476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e2ed63431920940).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55102)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5P_SET_DXPL_MPIO. Однако существуют условия, при которых HDF5 может отказаться от коллективного ввода-вывода и выполнить независимый ввод-вывод. Такие причины могут быть разными в разных процессах параллельного приложения. Эта function позволяет пользователю определить, что заставило библиотеку HDF5 пропускать коллективный ввод-вывод локально, то есть в локальном процессе, и глобально, во всех процессах.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55102):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_no_collective_cause(input_plist_id input_local_no_collective_cause input_global_no_collective_cause)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1961)

  Источник: [H5Ppublic.h:8477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8477) · [H5Ppublic.h:8532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e186c1865548ebda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51044)

  H5Pset_driver() устанавливает файловый драйвер driver_id для списка свойств доступа к файлу или передачи данных `plist_id` и предоставляет необязательную структуру, содержащую свойства, специфичные для драйвера, `driver_info.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51044):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver(input_plist_id input_driver_id input_driver_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1211)

  Источник: [H5Pfapl.c:1194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1194) · [H5Ppublic.h:4390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4390)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e2d7b897a6fde860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L48365)

  H5Pset_driver_by_name() устанавливает файловый драйвер по имени driver_name для списка свойств доступа к файлу или передачи данных, plist_id, и предоставляет необязательную string, содержащую свойства, специфичные для драйвера, `driver_config.`. string свойств драйвера будет скопирована в список свойств.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L48365):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_name(input_plist_id input_driver_name input_driver_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1296)

  Источник: [H5Pfapl.c:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1278) · [H5Ppublic.h:4419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4419)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4ab894822b099f7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46012)

  H5Pset_driver_by_value() устанавливает драйвер файла по значению driver_value для списка свойств доступа к файлу или передачи данных, plist_id, и предоставляет необязательную string, содержащую свойства, специфичные для драйвера, `driver_config.`. string свойств драйвера будет скопирована в список свойств.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46012):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_value(input_plist_id input_driver_value input_driver_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1383)

  Источник: [H5Pfapl.c:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1365) · [H5Ppublic.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5905af7e3411f59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46080)

  H5Pset_dxpl_mpio() устанавливает список свойств передачи данных `dxpl_id` для использования режима передачи `xfer_mode.`. Список свойств затем можно использовать для управления режимом передачи ввода-вывода во время операций ввода-вывода данных.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46080):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-542)

  Источник: [H5FDmpio.c:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L522) · [H5FDmpio.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_45afd92cbca1227d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46046)

  H5Pset_dxpl_mpio_chunk_opt() указывает, будет ли ввод-вывод выполняться как связанный ввод-вывод или как многочанковый ввод-вывод. Эта function переопределяет внутренний алгоритм библиотеки HDF5, определяющий, какой механизм использовать.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46046):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt(input_dxpl_id input_opt_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-669)

  Источник: [H5FDmpio.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L652) · [H5FDmpio.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33bfd08bdd55a113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L55919)

  H5Pset_dxpl_mpio_chunk_opt_num() устанавливает числовой порог для использования ввода-вывода связанных фрагментов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L55919):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(input_dxpl_id input_num_chunk_per_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-710)

  Источник: [H5FDmpio.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L695) · [H5FDmpio.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7b8052692efb06bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L55935)

  H5Pset_dxpl_mpio_chunk_opt_ratio() устанавливает порог использования коллективного ввода-вывода на основе соотношения процессов с коллективным доступом к dataset с фрагментированным storage. Решение о том, использовать ли коллективный ввод-вывод, принимается для каждого блока.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L55935):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio(input_dxpl_id input_percent_num_proc_per_chunk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-754)

  Источник: [H5FDmpio.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L736) · [H5FDmpio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_40ea1f89bb1681ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46064)

  H5Pset_dxpl_mpio_collective_opt() устанавливает список свойств передачи данных `dxpl_id` для использования режима передачи `opt_mode` при выполнении ввода-вывода. Это позволяет приложению указывать коллективный ввод-вывод на уровне интерфейса HDF5 (с помощью процедуры H5Pset_dxpl_mpio() API ), одновременно контролируя, выполняется ли фактический ввод-вывод коллективно (например, через MPI_File_write_at_all) или независимо (например, через MPI_File_write_at). Если для параметра коллективности на уровне интерфейса HDF5 (установленного с помощью H5Pset_dxpl_mpio()) не установлено значение H5FD_MPIO_COLLECTIVE, этот параметр будет игнорироваться.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46064):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_collective_opt(input_dxpl_id input_opt_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-626)

  Источник: [H5FDmpio.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L609) · [H5FDmpio.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7616d24c6fd8e28e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L42204)

  fapl_id, будет использоваться при доступе к целевому файлу внешней ссылки, связанной с `lapl_id.`.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L42204):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_fapl(input_lapl_id input_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1003)

  Источник: [H5Plapl.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L993) · [H5Ppublic.h:9641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9641)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_772b3803a43001f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55535)

  H5Pset_fapl_core() изменяет список свойств доступа к файлам для использования драйвера #H5FD_CORE.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55535):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDcore.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-583)

  Источник: [H5FDcore.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.c#L571) · [H5FDcore.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05767aad8d113360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55822)

  H5Pset_fapl_direct() устанавливает список свойств доступа к файлам `fapl_id` для использования драйвера прямого ввода-вывода #H5FD_DIRECT. С помощью этого драйвера данные записываются в файл или считываются из него синхронно, без кэширования системой.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55822):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_direct(input_fapl_id input_alignment input_block_size input_cbuf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDdirect.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=ru#line-219)

  Источник: [H5FDdirect.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.c#L207) · [H5FDdirect.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDdirect.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5bb5f96ff48cc90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L51894)

  H5Pset_fapl_family() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера семейства.

  **Результат:** \herr_t

  Успех: Неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L51894):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDfamily.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=ru#line-328)

  Источник: [H5FDfamily.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.c#L312) · [H5FDfamily.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDfamily.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2ce4d96b83a40458).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L52696)

  H5Pset_fapl_hdfs() изменяет список свойств доступа к файлам для использования драйвера #H5FD_HDFS.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L52696):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_hdfs(input_fapl_id input_fa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDhdfs.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=ru#line-572)

  Источник: [H5FDhdfs.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.c#L559) · [H5FDhdfs.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDhdfs.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a1365e8796df1e5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L52727)

  H5Pset_fapl_ioc() изменяет список свойств доступа к файлам для использования драйвера #H5FD_IOC.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L52727):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ioc(input_fapl_id input_vfd_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDioc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-314)

  Источник: [H5FDioc.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.c#L304) · [H5FDioc.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDioc.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8890d6cbd20222c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L50773)

  H5Pset_fapl_log() изменяет список свойств доступа к файлам для использования драйвера журналирования #H5FD_LOG. Драйвер виртуального файла регистрации (VFD) представляет собой клон стандартного драйвера SEC2 (#H5FD_SEC2) с дополнительными возможностями для регистрации показателей и активности VFD в файл.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L50773):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_log(input_fapl_id input_logfile input_flags input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDlog.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.c&lang=ru#line-259)

  Источник: [H5FDlog.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDlog.c#L248) · [H5FDlog.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDlog.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_445019f7f08459b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L52794)

  H5Pset_fapl_mirror() изменяет список свойств доступа к файлам для использования драйвера #H5FD_MIRROR.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L52794):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mirror(input_fapl_id input_fa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmirror.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=ru#line-1278)

  Источник: [H5FDmirror.c:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.c#L1268) · [H5FDmirror.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmirror.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec440af50abd95f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L47172)

  H5Pset_fapl_mpio() сохраняет предоставленные пользователем parameter MPI IO \p comm для коммуникатора и `info` для информации в списке свойств доступа к файлу `fapl_id.`. Этот список свойств затем можно использовать для создания и/или открытия файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L47172):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmpio.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-420)

  Источник: [H5FDmpio.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.c#L391) · [H5FDmpio.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmpio.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1f72049abd7aa781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53611)

  H5Pset_fapl_multi() устанавливает список свойств доступа к файлам `fapl_id` для использования многофайлового драйвера.

  **Результат:** \herr_t

  Успех: Неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  H5FD_mem_t mt, memb_map[H5FD_MEM_NTYPES];
  hid_t memb_fapl[H5FD_MEM_NTYPES];
  const char *memb[H5FD_MEM_NTYPES];
  haddr_t memb_addr[H5FD_MEM_NTYPES];

  // The mapping...
  for (mt=0; mt<H5FD_MEM_NTYPES; mt++) {
    memb_map[mt] = H5FD_MEM_SUPER;
  }
  memb_map[H5FD_MEM_DRAW] = H5FD_MEM_DRAW;

  // Member information
  memb_fapl[H5FD_MEM_SUPER] = H5P_DEFAULT;
  memb_name[H5FD_MEM_SUPER] = "%s.meta";
  memb_addr[H5FD_MEM_SUPER] = 0;

  memb_fapl[H5FD_MEM_DRAW] = H5P_DEFAULT;
  memb_name[H5FD_MEM_DRAW] = "%s.raw";
  memb_addr[H5FD_MEM_DRAW] = HADDR_MAX/2;

  hid_t fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_multi(fapl, memb_map, memb_fapl,
                    memb_name, memb_addr, true);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53611):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmulti.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-295)

  Источник: [H5FDmulti.c:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.c#L221) · [H5FDmulti.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e91f2858a48ec7d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53627)

  -------------------------------------------------------------------------- H5Pset_fapl_onion() устанавливает structure H5FD_onion_fapl_info_t для списка свойств доступа к файлу, который установлен для лукового драйвера VFD.

  **Результат:** \herr_t

  Успех: неотрицательное значение (SUCCEED).
  Сбой: отрицательное значение (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53627):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_onion(input_fapl_id input_fa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDonion.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-311)

  Источник: [H5FDonion.c:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.c#L298) · [H5FDonion.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDonion.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a83583a781106f70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53641)

  ------------------------------------------------------------------------- function: H5Pset_fapl_ros3

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53641):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3(input_fapl_id input_fa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-430)

  Источник: [H5FDros3.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L420) · [H5FDros3.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25c4d6428b1afe4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55776)

  H5Pset_fapl_ros3_block_caching() устанавливает parameter, управляющие тем, как драйвер #H5FD_ROS3 кэширует ввод-вывод, чтобы уменьшить количество запросов к S3. По умолчанию драйвер #H5FD_ROS3 выполняет ввод-вывод большими блоками фиксированного размера (по умолчанию #HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE byte), которые кэшируются в memory и используются для обслуживания запросов ввода-вывода. Эту function можно использовать для изменения parameter по умолчанию, чтобы они лучше соответствовали определенному шаблону ввода-вывода.

  **Результат:** SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55776):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1059)

  Источник: [H5FDros3.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L1050) · [H5FDros3.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce4dff3e40e94fa7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L47259)

  H5Pset_fapl_ros3_endpoint() изменяет существующий список свойств доступа к файлам, который используется драйвером #H5FD_ROS3, добавляя или обновляя конечную точку URL списка свойств. Если не указано, драйвер #H5FD_ROS3 использует стандартный s3.<region-code>.amazonaws.com, если только альтернативная конечная точка URL не указана в переменной среды AWS_ENDPOINT_URL_S3 или AWS_ENDPOINT_URL. Имейте в виду: чтобы сначала установить конечную точку, вам необходимо создать правильный список свойств доступа к файлу с помощью H5Pset_fapl_ros3() и использовать этот список в качестве входного argument function H5Pset_fapl_ros3_endpoint().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L47259):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_endpoint(input_fapl_id input_endpoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-934)

  Источник: [H5FDros3.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L924) · [H5FDros3.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_87232d12a080b40a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L47275)

  H5Pset_fapl_ros3_token() изменяет существующий список свойств доступа к файлам, который используется драйвером #H5FD_ROS3, путем добавления или обновления token сеанса/безопасности списка свойств. Имейте в виду: чтобы сначала установить token, вам необходимо создать правильный список свойств доступа к файлу с помощью H5Pset_fapl_ros() и использовать этот список в качестве входного argument function H5Pset_fapl_ros3_token().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L47275):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_token(input_fapl_id input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDros3.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-778)

  Источник: [H5FDros3.c:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.c#L767) · [H5FDros3.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDros3.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5decdc7de1a0573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L41926)

  ------------------------------------------------------------------------- function: H5Pset_fapl_sec2

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L41926):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_sec2(input_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDsec2.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.c&lang=ru#line-219)

  Источник: [H5FDsec2.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsec2.c#L207) · [H5FDsec2.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsec2.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85f37aa27b00ce41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L49448)

  H5Pset_fapl_split() — это function совместимости, которая позволяет многофайловому драйверу эмулировать разделенный драйвер из выпусков HDF5 1.0 и 1.2. Драйвер разделенного файла хранил метаданные и необработанные данные в отдельных файлах, но не обеспечивал механизма разделения type метаданных.

  **Результат:** \herr_t

  Успех: 0

  Ошибка: -1.

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  // Example 1: Both metadata and raw data files are in the same
  //            directory. Use Station1-m.h5 and Station1-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("Station1",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);

  // Example 2: metadata and raw data files are in different
  //            directories.  Use PointA-m.h5 and /pfs/PointA-r.h5 as
  //            the metadata and raw data files.
  hid_t fapl, fid;
  fapl = H5Pcreate(H5P_FILE_ACCESS);
  H5Pset_fapl_split(fapl, "-m.h5", H5P_DEFAULT, "/pfs/%s-r.h5", H5P_DEFAULT);
  fid=H5Fcreate("PointA",H5F_ACC_TRUNC,H5P_DEFAULT,fapl);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L49448):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_split(input_fapl input_meta_ext input_meta_plist_id input_raw_ext input_raw_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDmulti.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-206)

  Источник: [H5FDmulti.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.c#L192) · [H5FDmulti.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDmulti.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5dfd45641e69d9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L52859)

  H5Pset_fapl_splitter() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера разделителя.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L52859):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDsplitter.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=ru#line-260)

  Источник: [H5FDsplitter.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.c#L250) · [H5FDsplitter.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsplitter.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f5e786bafdc5cae1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L41934)

  ------------------------------------------------------------------------- function: H5Pset_fapl_stdio

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L41934):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_stdio(input_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDstdio.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.c&lang=ru#line-267)

  Источник: [H5FDstdio.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDstdio.c#L255) · [H5FDstdio.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDstdio.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfa7150faa909c2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53656)

  H5Pset_fapl_subfiling() изменяет список свойств доступа к файлам для использования драйвера #H5FD_SUBFILING.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53656):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_subfiling(input_fapl_id input_vfd_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDsubfiling.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-443)

  Источник: [H5FDsubfiling.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.c#L428) · [H5FDsubfiling.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDsubfiling/H5FDsubfiling.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_51c4da2d5a1c683a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L41942)

  ------------------------------------------------------------------------- function: H5Pset_fapl_windows

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L41942):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_windows(input_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDwindows.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.c&lang=ru#line-43)

  Источник: [H5FDwindows.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDwindows.c#L25) · [H5FDwindows.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDwindows.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64039ee07a212183).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Размещение, блоки и фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `plist_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `cd_nelmts`, `cd_values`, `flags`, `filter`, `dim`, `fill_time`, `alloc_time`, `value` | Размеры chunk, фильтр и массив его параметров, уровень сжатия и режим заполнения/выделения. Значение fill передают с type_id. |

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L42627)

  1.8.5 function расширена для работы со списками свойств создания групп.

  **Результат:** Успех: true, если доступны все фильтры, false, если один или несколько фильтров в данный момент недоступны.
  Сбой: FAIL при ошибке.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L42627):**

  ```lm2
  document\hdf5\hdf5\H5Pall_filters_avail(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-930)

  Источник: [H5Pocpl.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L917) · [H5Ppublic.h:1975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfc9d9864bfd4502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L52522)

  H5Pfill_value_defined() определяет, определено ли значение заполнения в списке свойств создания dataset. `plist.` Допустимые значения, возвращаемые в статусе:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L52522):**

  ```lm2
  document\hdf5\hdf5\H5Pfill_value_defined(input_plist input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3384)

  Источник: [H5Pdcpl.c:3374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3374) · [H5Ppublic.h:5887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b423843e91771bb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L52479)

  H5Pget_alloc_time() извлекает время выделения места для хранения необработанных данных dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Настройка времени возвращается в `alloc_time` в виде одного из следующих значений:

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L52479):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alloc_time(input_plist_id input_alloc_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3502)

  Источник: [H5Ppublic.h:5920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5920) · [H5Ppublic.h:5967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce034d0de3d62768).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52067)

  H5Pget_chunk() извлекает размер фрагментов необработанных данных фрагментированного dataset макета. Эта function действительна только для списков свойств создания dataset. В лучшем случае будут инициализированы элементы `max_ndims` из `dim`.

  **Результат:** Возвращает размерность чанка в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52067):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk(input_plist_id input_max_ndims input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2060)

  Источник: [H5Ppublic.h:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5968) · [H5Ppublic.h:5989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_55fd136050832bba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L54742)

  H5Pget_chunk_cache() извлекает количество слотов фрагментов в hash table cache фрагментов необработанных данных, максимально возможное количество byte в cache фрагментов необработанных данных и значение политики вытеснения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L54742):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-816)

  Источник: [H5Ppublic.h:7343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7343) · [H5Ppublic.h:7373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_762e75df3d158d30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55047)

  H5Pget_chunk_opts() извлекает настройку параметра реберного фрагмента, хранящуюся в списке свойств создания dataset `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55047):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_opts(input_plist_id input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2667)

  Источник: [H5Ppublic.h:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5990) · [H5Ppublic.h:6015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6015)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02770b92c5284250).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L56542)

  H5Pget_external() возвращает информацию о внешнем файле. Внешний файл определяется его index `idx`, который представляет собой число от нуля до N-1, где N — значение, возвращаемое функцией H5Pget_external_count(). В array `name` копируется не более символов `name_size`. Если имя внешнего файла длиннее `name_size` с нулевым ограничителем, return value не завершается нулем (аналогично strncpy()).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L56542):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external(input_plist_id input_idx input_name_size input_name input_offset input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2833)

  Источник: [H5Ppublic.h:6073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6073) · [H5Ppublic.h:6110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6110)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ad5beb765137509).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L42639)

  ------------------------------------------------------------------------- function: H5Pget_external_count

  **Результат:** Успех: количество внешних файлов.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L42639):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external_count(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2788)

  Источник: [H5Pdcpl.c:2776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2776) · [H5Ppublic.h:6112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6112)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1de738d357c04e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L52506)

  H5Pget_fill_time() проверяет список свойств создания dataset plist_id, чтобы определить, когда значения заполнения должны быть записаны в dataset. Допустимые значения, возвращаемые в `fill_time`, следующие:

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L52506):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_time(input_plist_id input_fill_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3582)

  Источник: [H5Ppublic.h:6129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6129) · [H5Ppublic.h:6172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be646090f00f23da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51376)

  value H5Pget_fill_value() возвращает значение заполнения dataset, определенное в списке свойств создания dataset `plist_id.` Значение заполнения возвращается через pointer `value` и преобразуется в datatype, указанный `type_id.`. Этот datatype может отличаться от datatype значения заполнения в списке свойств, но библиотека HDF5 должна иметь возможность конвертировать между ними datatype.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51376):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_value(input_plist_id input_type_id input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3280)

  Источник: [H5Ppublic.h:6173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6173) · [H5Ppublic.h:6209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02de394fb483fee3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L56498)

  H5Pget_filter1() возвращает информацию о фильтре, заданном его номером фильтра, в конвейере фильтров, указанном списком свойств, с которым он связан.

  **Результат:** Возвращает идентификатор фильтра в случае успеха;  В противном случае возвращает отрицательное значение. См.: #H5Z_filter_t.

  **Форма вызова [`H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L56498):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter1(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1643)

  Источник: [H5Ppublic.h:10420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10420) · [H5Ppublic.h:10475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4fc4faf838eab19e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L56472)

  H5Pget_filter2() возвращает информацию о фильтре, указанном его номером фильтра, в конвейере фильтров, указанном в списке свойств, с которым он связан.

  **Результат:** Возвращает отрицательное значение в случае неудачи и идентификатор фильтра в случае успеха (см. #H5Z_filter_t):
  - #H5Z_FILTER_DEFLATE Фильтр сжатия данных, использующий алгоритм gzip.
  - #H5Z_FILTER_SHUFFLE Фильтр перетасовки данных
  - #H5Z_FILTER_FLETCHER32 Фильтр обнаружения ошибок, использующий алгоритм контрольной суммы Fletcher32.
  - #H5Z_FILTER_SZIP Фильтр сжатия данных, использующий алгоритм SZIP.
  - #H5Z_FILTER_NBIT Фильтр сжатия данных, использующий N-битный алгоритм.
  - #H5Z_FILTER_SCALEOFFSET Фильтр сжатия данных, использующий алгоритм offset масштаба.

  **Форма вызова [`H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L56472):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter2(input_plist_id input_idx input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-748)

  Источник: [H5Ppublic.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2075) · [H5Ppublic.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_db838ca24061b40b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L46879)

  H5Pget_filter_by_id1() возвращает информацию о фильтре, указанную в `id`, идентификаторе фильтра.

  **Результат:** Возвращает неотрицательное значение в случае успеха;  В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L46879):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id1(input_plist_id input_id input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1720)

  Источник: [H5Ppublic.h:10478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10478) · [H5Ppublic.h:10532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_294fa83d295d95bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L46855)

  H5Pget_filter_by_id2() возвращает информацию о фильтре, указанном в `filter_id`, идентификаторе фильтра.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L46855):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id2(input_plist_id input_filter_id input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-873)

  Источник: [H5Ppublic.h:2139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2139) · [H5Ppublic.h:2194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3607476dd3a0206).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L42531)

  1.10.0 #H5D_VIRTUAL добавлен в этот выпуск.

  **Результат:** Успех: type макета.

  Сбой: H5D_LAYOUT_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L42531):**

  ```lm2
  document\hdf5\hdf5\H5Pget_layout(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1968)

  Источник: [H5Pdcpl.c:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L1956) · [H5Ppublic.h:6210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_560f15d0e02a24bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L42647)

  ------------------------------------------------------------------------- function: H5Pget_nfilters

  **Результат:** Успех: количество фильтров или ноль, если их нет.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L42647):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nfilters(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-703)

  Источник: [H5Pocpl.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L685) · [H5Ppublic.h:2197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_79220331d46095d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L54566)

  H5Pget_virtual_count() получает количество сопоставлений для виртуального dataset, список свойств создания которого указан в `dcpl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L54566):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_count(input_dcpl_id input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2322)

  Источник: [H5Ppublic.h:6245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6245) · [H5Ppublic.h:6264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f1eb96f0da15501).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L55662)

  H5Pget_virtual_dsetname() принимает список свойств создания dataset для виртуального dataset, `dcpl_id`, index сопоставления, index, размер имени dataset для исходного dataset, размер и извлекает имя исходного dataset, используемого при сопоставлении.

  **Результат:** Возвращает длину имени dataset в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L55662):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_dsetname(input_dcpl_id input_index input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2573)

  Источник: [H5Ppublic.h:6265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6265) · [H5Ppublic.h:6300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4fcce685634f382a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L55676)

  H5Pget_virtual_filename() принимает список свойств создания dataset для виртуального dataset, `dcpl_id`, index сопоставления, index, размер имени файла для исходного dataset, размер и извлекает имя файла для исходного dataset, используемого при сопоставлении.

  **Результат:** Возвращает длину имени файла в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L55676):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_filename(input_dcpl_id input_index input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2516)

  Источник: [H5Ppublic.h:6301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6301) · [H5Ppublic.h:6337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dbd4476ee1273b55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L53440)

  H5Pget_virtual_prefix() извлекает префикс, примененный к пути всех пройденных исходных файлов VDS.

  **Результат:** В случае успеха возвращает неотрицательное значение, указывающее размер префикса в byte без терминатора NULL; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L53440):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_prefix(input_dapl_id input_prefix input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1522)

  Источник: [H5Ppublic.h:7415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7415) · [H5Ppublic.h:7448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2226dcec307636c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L53905)

  H5Pget_virtual_printf_gap() возвращает максимальное количество отсутствующих файлов и/или dataset в стиле printf для определения размера неограниченного виртуального dataset `gap_size` с использованием списка свойств доступа для виртуального dataset `dapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L53905):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1255)

  Источник: [H5Ppublic.h:7449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7449) · [H5Ppublic.h:7474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8840ee1a0ac095c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54193)

  H5Pget_virtual_spatial_tree() извлекает настройку flag <i>use пространственного дерева</i> для списка свойств создания dataset `dcpl_id.`. Этот параметр определяет, будет ли dataset, созданный с помощью списка свойств создания dataset `dcpl_id`, строить пространственное дерево и использовать его в попытке оптимизировать определенные операции. Значение параметра возвращается в виде boolean pointer use_tree.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54193):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1584)

  Источник: [H5Pdapl.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1559) · [H5Ppublic.h:6039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4832d7e065e065f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L55327)

  H5Pget_virtual_srcspace() принимает список свойств создания dataset для виртуального dataset `dcpl_id` и index сопоставления `index` и возвращает идентификатор dataspace для выбора в исходном dataset, используемом при сопоставлении.

  **Результат:** \hid_t{действительный идентификатор dataspace}

  Возвращает идентификатор dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L55327):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_srcspace(input_dcpl_id input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2416)

  Источник: [H5Pdcpl.c:2402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2402) · [H5Ppublic.h:6338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6338)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4b4032130a1b330).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L52600)

  dapl_id

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L52600):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_view(input_dapl_id input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1114)

  Источник: [H5Ppublic.h:7475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7475) · [H5Ppublic.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8dd681922ce78915).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L55339)

  H5Pget_virtual_vspace() принимает список свойств создания dataset для виртуального dataset `dcpl_id` и index сопоставления `index` и возвращает идентификатор dataspace для выбора в виртуальном dataset, используемом при сопоставлении.

  **Результат:** \hid_t{действительный идентификатор dataspace}

  Возвращает идентификатор dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L55339):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_vspace(input_dcpl_id input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2363)

  Источник: [H5Pdcpl.c:2349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2349) · [H5Ppublic.h:6363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_96e268233d36a46a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L46900)

  H5Pmodify_filter() изменяет указанный `filter` в конвейере фильтра. `plist_id` должен быть списком свойств создания dataset или группы.

  **Результат:** \herr_t

  **Форма вызова [`H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L46900):**

  ```lm2
  document\hdf5\hdf5\H5Pmodify_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-537)

  Источник: [H5Ppublic.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2254) · [H5Ppublic.h:2281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1701c90f80f656d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L46829)

  H5Premove_filter() удаляет указанный `filter` из конвейера фильтра в списке свойств создания dataset или группы `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L46829):**

  ```lm2
  document\hdf5\hdf5\H5Premove_filter(input_plist_id input_filter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-997)

  Источник: [H5Pocpl.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L986) · [H5Ppublic.h:2283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dfc9f9ddf8bb5cab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L45836)

  H5Pset_alloc_time() устанавливает время выделения места для хранения необработанных данных dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Время указывается в `alloc_time` с одним из следующих значений:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L45836):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alloc_time(input_plist_id input_alloc_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3417)

  Источник: [H5Pdcpl.c:3405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3405) · [H5Ppublic.h:6388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ccefdad4d7b8937e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52013)

  H5Pset_chunk() устанавливает размер фрагментов, используемых для хранения фрагментированного dataset макета. Эта function действительна только для списков свойств создания dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52013):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk(input_plist_id input_ndims input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2006)

  Источник: [H5Ppublic.h:6446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6446) · [H5Ppublic.h:6495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_445236f296ebe132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55752)

  H5Pset_chunk_cache() устанавливает количество элементов, общее количество byte и значение политики вытеснения в cache фрагментов необработанных данных в списке свойств доступа к dataset. После вызова этой function значения, установленные в списке свойств, переопределят значения в списке свойств доступа к файлу.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55752):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-771)

  Источник: [H5Pdapl.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L746) · [H5Ppublic.h:7572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc08e2e98a73a54c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56147)

  #H5D_CHUNK_DONT_FILTER_PARTIAL_CHUNKS Если этот параметр включен, фильтры не применяются к частям частичных ребер. Если этот параметр отключен, частичные фрагменты ребер фильтруются. Включение этой опции повысит производительность при добавлении к dataset и, при использовании фильтров сжатия, предотвратит перераспределение этих фрагментов. dataset, созданные с включенной этой опцией, будут недоступны в версиях библиотеки HDF5 до выпуска 1.10. По умолчанию: `Disabled` 0 (zero) Отключает опцию; частичные фрагменты ребер будут сжаты.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56147):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_opts(input_plist_id input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2615)

  Источник: [H5Pdcpl.c:2604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2604) · [H5Ppublic.h:6496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_72049c3208f9d210).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56114)

  H5Pset_deflate() устанавливает method сжатия Deflate и уровень сжатия `level` для списка свойств создания dataset или группы, `plist_id.`.

  **Результат:** \herr_t

  \par_compr_note

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56114):**

  ```lm2
  document\hdf5\hdf5\H5Pset_deflate(input_plist_id input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1044)

  Источник: [H5Pocpl.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L1028) · [H5Ppublic.h:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bf5fd97f5dea898c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L48293)

  Первый вызов H5Pset_external() устанавливает свойство внешнего storage в списке свойств, тем самым обозначая, что dataset будет храниться в одном или нескольких файлах, отличных от HDF5, внешних по отношению к файлу HDF5. Этот вызов также добавляет имя файла в качестве первого файла в списке внешних файлов. Последующие вызовы function добавляют указанный файл в качестве следующего файла в списке.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L48293):**

  ```lm2
  document\hdf5\hdf5\H5Pset_external(input_plist_id input_name input_offset input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2718)

  Источник: [H5Pdcpl.c:2697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2697) · [H5Ppublic.h:6594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_069fa8b347fc57c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L45852)

  H5Pset_fill_time() устанавливает время записи значений заполнения в dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Время указывается в `fill_time` с одним из следующих значений:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L45852):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_time(input_plist_id input_fill_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3540)

  Источник: [H5Pdcpl.c:3529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3529) · [H5Ppublic.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6645)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4e3a64e27d555c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51079)

  H5Pset_fill_value() устанавливает значение заполнения для dataset в списке свойств создания dataset. `value` интерпретируется как datatype `type_id.`. Этот datatype может отличаться от datatype dataset, но библиотека HDF5 должна иметь возможность преобразовывать `value` в datatype dataset при создании dataset.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51079):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_value(input_plist_id input_type_id input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3096)

  Источник: [H5Pdcpl.c:3081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3081) · [H5Ppublic.h:6687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6687)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec0ec699f864c6a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L46912)

  H5Pset_filter() добавляет указанный идентификатор `filter` и соответствующие свойства в конец конвейера выходного фильтра.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L46912):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-595)

  Источник: [H5Ppublic.h:2495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2495) · [H5Ppublic.h:2761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4ad62bb2b585eb8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L46813)

  H5Pset_filter_callback() устанавливает пользовательскую callback фильтра `func` в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L46813):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter_callback(input_plist_id input_func input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1319)

  Источник: [H5Pdxpl.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1307) · [H5Ppublic.h:8228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ecb2af2043b683ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L42599)

  1.8.5 function расширена для работы со списками свойств создания групп. 1.6.3 Ошибка в вычислении контрольной суммы в системах с прямым порядком байтов исправлена ​​в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L42599):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fletcher32(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1087)

  Источник: [H5Pocpl.c:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L1076) · [H5Ppublic.h:2763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2763)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_34c4cf1ba8885dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L45868)

  H5Pset_layout() устанавливает type storage, используемого для хранения необработанных данных для dataset. Эта function действительна только для списков свойств создания dataset.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L45868):**

  ```lm2
  document\hdf5\hdf5\H5Pset_layout(input_plist_id input_layout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1908)

  Источник: [H5Pdcpl.c:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L1898) · [H5Ppublic.h:6773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7164b772c71a6eb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L46795)

  H5Pset_scaleoffset() устанавливает фильтр offset масштаба #H5Z_FILTER_SCALEOFFSET для dataset.

  **Результат:** \herr_t

  \par_compr_note

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L46795):**

  ```lm2
  document\hdf5\hdf5\H5Pset_scaleoffset(input_plist_id input_scale_type input_scale_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3036)

  Источник: [H5Pdcpl.c:3010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3010) · [H5Ppublic.h:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6902)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_695a1cda07a3356d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L42615)

  ------------------------------------------------------------------------- function: H5Pset_shuffle

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L42615):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shuffle(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2944)

  Источник: [H5Pdcpl.c:2932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2932) · [H5Ppublic.h:6737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6737)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ddd97151353fae5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L56665)

  ------------------------------------------------------------------------- function: H5Pset_szip

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L56665):**

  ```lm2
  document\hdf5\hdf5\H5Pset_szip(input_plist_id input_options_mask input_pixels_per_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2879)

  Источник: [H5Pdcpl.c:2865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2865) · [H5Ppublic.h:7168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12f7bb9990a1241d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L50986)

  src_file_name. dataset может еще не существовать. Имя dataset можно указать с помощью оператора `printf` в стиле C, как описано ниже. H5Pset_virtual() сопоставляет элементы виртуального dataset (VDS), описанного идентификатором виртуального dataspace `vspace_id`, с элементами исходного dataset, описанными идентификатором dataspace исходного dataset `src_space_id.`. Исходный dataset идентифицируется по имени файла, в котором он расположен, src_file_name, и имени dataset. `src_dset_name.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L50986):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual(input_dcpl_id input_vspace_id input_src_file_name input_src_dset_name input_src_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2111)

  Источник: [H5Pdcpl.c:2093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2093) · [H5Ppublic.h:7170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b85f80eea091d7bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L47209)

  H5Pset_virtual_prefix() устанавливает префикс, который будет применяться к пути любых пройденных исходных файлов VDS. Префикс добавляется к имени файла, хранящемуся в виртуальном файле VDS, заданном с помощью H5Pset_virtual().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L47209):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_prefix(input_dapl_id input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1490)

  Источник: [H5Pdapl.c:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1471) · [H5Ppublic.h:7760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a3f67c135f8cb93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L51670)

  H5Pset_virtual_printf_gap() устанавливает список свойств доступа для виртуального dataset `dapl_id`, чтобы указать библиотеке прекратить поиск сопоставленных данных, хранящихся в файлах и/или dataset с именами в стиле printf, после того, как файлы и/или dataset gap_size не найдены. Найденные исходные файлы и dataset будут определять размер неограниченного виртуального dataset с помощью сопоставлений в стиле printf.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L51670):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1219)

  Источник: [H5Pdapl.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1195) · [H5Ppublic.h:7786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07974b37e92f6369).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52135)

  H5Pset_virtual_spatial_tree() устанавливает flag дерева использования для списка свойств создания dataset. `dcpl_id.` dataset, созданные с помощью списка свойств создания dataset `dcpl_id`, будут строить пространственное дерево и использовать его в попытке оптимизировать операции проверки пересечений при сопоставлениях, когда для `use_tree` установлено значение true.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52135):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1633)

  Источник: [H5Pdapl.c:1608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1608) · [H5Ppublic.h:6563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88c150cdd15b5f83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L45900)

  H5Pset_virtual_view() принимает список свойств доступа для виртуального dataset `dapl_id` и flag `view` и устанавливает представление VDS в соответствии со значением flag.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L45900):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_view(input_dapl_id input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1079)

  Источник: [H5Pdapl.c:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1061) · [H5Ppublic.h:7828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6865cd34bcebcca2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Cache и буферизация

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Ёмкость cache/буфера, число хеш-слотов и политика вытеснения; threshold/alignment задают выравнивание, tconv/bkg — рабочую память преобразования типов. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54118)

  H5Pget_alignment() извлекает текущие настройки свойств alignment из списка свойств доступа к файлу. Пороговые pointer и/или pointer `alignment` могут быть null pointer (NULL).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54118):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alignment(input_fapl_id input_threshold input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1117)

  Источник: [H5Ppublic.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3390) · [H5Ppublic.h:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3410)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8501c5765d22aec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L54329)

  H5Pget_all_coll_metadata_ops() извлекает настройку чтения коллективных метаданных из списка свойств доступа `plist_id` в `is_collective.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L54329):**

  ```lm2
  document\hdf5\hdf5\H5Pget_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5210)

  Источник: [H5Ppublic.h:5589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5589) · [H5Ppublic.h:5608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5608)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5abb73e13b9bb8e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L54507)

  H5Pget_buffer() считывает значения, ранее установленные с помощью H5Pset_buffer().

  **Результат:** Возвращает размер buffer в byte в случае успеха; в противном случае 0 в случае сбоя.

  **Форма вызова [`H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L54507):**

  ```lm2
  document\hdf5\hdf5\H5Pget_buffer(input_plist_id input_tconv input_bkg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1138)

  Источник: [H5Ppublic.h:7888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7888) · [H5Ppublic.h:7910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e693514357af6e12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54159)

  H5Pget_cache() извлекает максимально возможное количество элементов в cache фрагментов необработанных данных, максимально возможное количество byte в cache фрагментов необработанных данных и значение политики вытеснения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54159):**

  ```lm2
  document\hdf5\hdf5\H5Pget_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2199)

  Источник: [H5Ppublic.h:3411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3411) · [H5Ppublic.h:3445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9e46fe4a7350f973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L54339)

  {Режим по умолчанию:} Независимый (\TText{0}) H5Pget_coll_metadata_write() извлекает настройки записи коллективных метаданных из свойства доступа к файлу в `is_collective.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L54339):**

  ```lm2
  document\hdf5\hdf5\H5Pget_coll_metadata_write(input_plist_id input_is_collective)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5732)

  Источник: [H5Ppublic.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5638) · [H5Ppublic.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b1098cf0f63cb096).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55001)

  H5Pget_elink_file_cache_size() извлекает количество файлов, которые могут оставаться открытыми в cache открытых файлов по внешней ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55001):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2958)

  Источник: [H5Ppublic.h:3584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3584) · [H5Ppublic.h:3600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7a2c0659df534fa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54000)

  H5Pget_file_space_page_size() извлекает размер страницы файлового пространства для постраничного агрегирования в parameter `fsp_size.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54000):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_page_size(input_plist_id input_fsp_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1414)

  Источник: [H5Ppublic.h:2837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2837) · [H5Ppublic.h:2857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00d293aa7993d048).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L53950)

  Возвращает текущий минимальный размер (в byte) новых выделенных блоков метаданных. Этот параметр извлекается из списка свойств доступа к файлам `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L53950):**

  ```lm2
  document\hdf5\hdf5\H5Pget_meta_block_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2578)

  Источник: [H5Ppublic.h:3933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3933) · [H5Ppublic.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f46374cc55dcbad5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L54935)

  H5Pget_metadata_read_attempts() извлекает количество попыток чтения, заданное в списке свойств доступа к файлу `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L54935):**

  ```lm2
  document\hdf5\hdf5\H5Pget_metadata_read_attempts(input_plist_id input_attempts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4512)

  Источник: [H5Ppublic.h:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3953) · [H5Ppublic.h:4034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_76c0fb75168c905c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L54859)

  H5Pget_page_buffer_size() извлекает `buf_size`, максимальный размер страничного buffer в byte, `min_meta_perc`, минимальный процент метаданных и `min_raw_perc`, минимальный процент необработанных данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L54859):**

  ```lm2
  document\hdf5\hdf5\H5Pget_page_buffer_size(input_plist_id input_buf_size input_min_meta_perc input_min_raw_perc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5811)

  Источник: [H5Ppublic.h:4098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4098) · [H5Ppublic.h:4123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_382cd67fd9d28192).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L54614)

  H5Pget_sieve_buf_size() извлекает размер, текущий максимальный размер сеточного buffer данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L54614):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sieve_buf_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2649)

  Источник: [H5Ppublic.h:4125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4125) · [H5Ppublic.h:4145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a308f143458dd077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L51915)

  H5Pset_alignment() устанавливает свойства alignment списка свойств доступа к файлу, так что любой файловый object, размер которого больше или равен `threshold` byte, будет выровнен по address, кратному `alignment.`. address относятся к концу пользовательского блока; alignment рассчитывается путем вычитания размера пользовательского блока из абсолютного address файла, а затем корректировки address, кратного `alignment.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L51915):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alignment(input_fapl_id input_threshold input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1080)

  Источник: [H5Pfapl.c:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1058) · [H5Ppublic.h:4201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcd005d9a9f3ec4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52233)

  H5Pset_all_coll_metadata_ops() устанавливает режим ввода-вывода метаданных для операций чтения в списке свойств доступа `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52233):**

  ```lm2
  document\hdf5\hdf5\H5Pset_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5162)

  Источник: [H5Pfapl.c:5144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5144) · [H5Ppublic.h:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5520)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0049f74eb042f499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L55595)

  Учитывая список свойств передачи dataset, H5Pset_buffer() устанавливает максимальный размер для buffer преобразования type и фонового buffer и дополнительно предоставляет pointer на buffer, выделенные приложением. Если размер buffer меньше, чем весь объем данных, передаваемых между приложением и файлом, и требуется buffer преобразования type или фоновый buffer, то будет использоваться полосовой анализ.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L55595):**

  ```lm2
  document\hdf5\hdf5\H5Pset_buffer(input_plist_id input_size input_tconv input_bkg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1099)

  Источник: [H5Pdxpl.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1080) · [H5Ppublic.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7ef6e5ada1485523).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52101)

  H5Pset_cache() устанавливает количество элементов, общее количество byte и значение политики вытеснения для всех dataset в файле в списке свойств доступа к файлу.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52101):**

  ```lm2
  document\hdf5\hdf5\H5Pset_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2156)

  Источник: [H5Ppublic.h:4238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4238) · [H5Ppublic.h:4329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f50acf84cfb5fa73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52244)

  {Режим по умолчанию:} Независимый (\TText{0}) H5Pset_coll_metadata_write() сообщает библиотеке HDF5, следует ли выполнять запись метаданных коллективно (1) или независимо (0).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52244):**

  ```lm2
  document\hdf5\hdf5\H5Pset_coll_metadata_write(input_plist_id input_is_collective)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5257)

  Источник: [H5Pfapl.c:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5246) · [H5Ppublic.h:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56270e849418b325).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56084)

  Мотивация

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  status = H5Pset_elink_file_cache_size(fapl_id, 8);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56084):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2925)

  Источник: [H5Pfapl.c:2911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2911) · [H5Ppublic.h:4470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31a965b1df644b0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L51758)

  H5Pset_file_space_page_size() устанавливает размер страницы файлового пространства fsp_size, используемый при страничной агрегации и страничной буферизации.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L51758):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_page_size(input_plist_id input_fsp_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1378)

  Источник: [H5Pfcpl.c:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1368) · [H5Ppublic.h:3076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f46081bef942e166).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L51701)

  H5Pset_meta_block_size() устанавливает минимальный размер (в byte) выделяемых блоков метаданных, если #H5FD_FEAT_AGGREGATE_METADATA установлен драйвером VFL.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L51701):**

  ```lm2
  document\hdf5\hdf5\H5Pset_meta_block_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2548)

  Источник: [H5Pfapl.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2528) · [H5Ppublic.h:5227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d8f4b7ecc07da8c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56015)

  H5Pset_metadata_read_attempts() устанавливает количество операций чтения, которые библиотека будет предпринимать при чтении метаданных с контрольной суммой в файле HDF5, открытом с доступом SWMR. При чтении таких метаданных библиотека сравнивает контрольную сумму, вычисленную для только что прочитанных метаданных, с контрольной суммой, хранящейся в фрагменте контрольной суммы. При выполнении операций SWMR над файлом проверка контрольной суммы может завершиться неудачно, если библиотека считывает данные в неатомарной системе. Чтобы исправить такие ситуации, библиотека будет неоднократно считывать фрагмент метаданных до тех пор, пока проверка не пройдет или, наконец, не произойдет сбой чтения, когда будет достигнуто разрешенное количество попыток.

  **Результат:** \herr_t

  Режимы отказа:
  - Когда пользователь устанавливает количество попыток чтения \TText{0}.
  - Когда список входных свойств не является списком свойств доступа к файлу.
  - Когда библиотека не может установить количество попыток чтения в списке свойств доступа к файлу.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56015):**

  ```lm2
  document\hdf5\hdf5\H5Pset_metadata_read_attempts(input_plist_id input_attempts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4478)

  Источник: [H5Pfapl.c:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4462) · [H5Ppublic.h:5259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2fd311d8a0c0fc72).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55888)

  H5Pset_page_buffer_size() устанавливает buf_size, максимальный размер страничного buffer в byte. Значение по умолчанию равно нулю, что означает, что буферизация страниц отключена. Когда установлен ненулевой размер buffer страницы, библиотека включит буферизацию страницы, если этот размер больше или равен размеру одной страницы, если стратегия выгружаемого файлового пространства включена с использованием function H5Pset_file_space_strategy() и H5Pset_file_space_page_size().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55888):**

  ```lm2
  document\hdf5\hdf5\H5Pset_page_buffer_size(input_plist_id input_buf_size input_min_meta_per input_min_raw_per)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5767)

  Источник: [H5Pfapl.c:5755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5755) · [H5Ppublic.h:5741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d852bc3692c1f601).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55370)

  H5Pset_sieve_buf_size() устанавливает `size`, максимальный размер в byte buffer фильтрации данных, который используется файловыми драйверами, способными использовать просеивание данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55370):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sieve_buf_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2619)

  Источник: [H5Pfapl.c:2599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2599) · [H5Ppublic.h:5398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_52d495e1e8af5945).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Создание объектов и разрешение имён

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Порядок создания, переход между компактным/плотным хранением, кодировка имён и правила разрешения ссылок/копирования. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54978)

  H5Pget_attr_creation_order() извлекает настройки для отслеживания и индексации порядка создания атрибутов object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54978):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-323)

  Источник: [H5Ppublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1997) · [H5Ppublic.h:2038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cad4aabc935e783c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55230)

  H5Pget_attr_phase_change() извлекает пороговые значения для хранения атрибутов object. Эти пороговые значения определяют точку, в которой storage атрибутов меняется с компактного (т. е. хранения в заголовке object) на плотное (т. е. storage в heap и индексируется с помощью B-дерева).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55230):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-240)

  Источник: [H5Ppublic.h:2039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2039) · [H5Ppublic.h:2074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35900957fe045240).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53188)

  H5Pget_char_encoding() извлекает кодировку символов, используемую для кодирования имен ссылок или атрибутов, созданных с помощью списка свойств `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53188):**

  ```lm2
  document\hdf5\hdf5\H5Pget_char_encoding(input_plist_id input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pstrcpl.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=ru#line-170)

  Источник: [H5Ppublic.h:9282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9282) · [H5Ppublic.h:9310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4479170c81290d30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L54949)

  H5Pget_copy_object() извлекает свойства, указанные в настоящий момент в списке свойств копии object `plist_id`, который будет вызываться при создании новой копии существующего object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L54949):**

  ```lm2
  document\hdf5\hdf5\H5Pget_copy_object(input_plist_id input_copy_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-641)

  Источник: [H5Ppublic.h:9876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9876) · [H5Ppublic.h:9900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_32680744179f8e68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L54964)

  H5Pget_create_intermediate_group() определяет, установлен ли список свойств создания ссылок `plist_id`, позволяющий function, создающим object в группах, отличных от текущей рабочей группы, создавать промежуточные группы, которые могут отсутствовать на пути нового или перемещаемого object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L54964):**

  ```lm2
  document\hdf5\hdf5\H5Pget_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plcpl.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=ru#line-167)

  Источник: [H5Ppublic.h:8868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8868) · [H5Ppublic.h:8898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8898)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69db0afe4261b570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54176)

  H5Pget_dset_no_attrs_hint() извлекает параметр подсказки <i>no dataset Attributes</i> для списка свойств создания dataset. `dcpl_id.` Этот параметр используется для информирования библиотеки о необходимости создания минимизированных заголовков object dataset, если это значение истинно. Значение параметра возвращается в виде минимизации boolean pointer.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54176):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3625)

  Источник: [H5Ppublic.h:6016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6016) · [H5Ppublic.h:6038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17446faf8bde9e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L53430)

  H5Pget_efile_prefix() извлекает префикс пути к файловой системе для поиска внешних файлов, связанных с dataset, использующим внешнее storage. Это будет значение, установленное с помощью H5Pset_efile_prefix() или значение по умолчанию библиотеки HDF5.

  **Результат:** Возвращает размер `prefix`, а string префикса будет сохранена в `prefix` в случае успеха.
  В противном случае возвращается отрицательное значение, и содержимое `prefix` будет неопределенным.

  **Форма вызова [`H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L53430):**

  ```lm2
  document\hdf5\hdf5\H5Pget_efile_prefix(input_dapl_id input_prefix input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1434)

  Источник: [H5Ppublic.h:7375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7375) · [H5Ppublic.h:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e800c65401e263f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L54921)

  H5Pget_elink_acc_flags() извлекает flag доступа к файлу, используемый для открытия целевого файла внешней ссылки, из указанного списка свойств доступа к ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L54921):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_acc_flags(input_lapl_id input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1099)

  Источник: [H5Ppublic.h:9353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9353) · [H5Ppublic.h:9393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb4f449090c3b624).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53045)

  H5Pget_elink_cb() извлекает определяемую пользователем callback обхода внешней ссылки, определенную в указанном списке свойств доступа к ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53045):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_cb(input_lapl_id input_func input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1171)

  Источник: [H5Ppublic.h:9394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9394) · [H5Ppublic.h:9436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fd05ed523443128c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L53570)

  H5Pget_elink_prefix() извлекает префикс, примененный к пути любых пройденных внешних ссылок.

  **Результат:** В случае успеха возвращает неотрицательное значение, указывающее размер префикса в byte без терминатора NULL; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L53570):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_prefix(input_plist_id input_prefix input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-956)

  Источник: [H5Ppublic.h:9460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9460) · [H5Ppublic.h:9490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e0c6fa1856b0eeab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55196)

  H5Pget_est_link_info() извлекает две настройки из списка свойств создания группы `plist_id`: предполагаемое количество ссылок, которые, как ожидается, будут вставлены в группу, созданную с помощью списка свойств, и предполагаемую среднюю длину этих имен ссылок.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55196):**

  ```lm2
  document\hdf5\hdf5\H5Pget_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-372)

  Источник: [H5Ppublic.h:8920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8920) · [H5Ppublic.h:8949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca03412fda38390a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54987)

  H5Pget_link_creation_order() запрашивает список свойств создания группы или файла, `plist_id`, и возвращает flag, указывающий, отслеживается и/или индексируется ли порядок создания ссылок в группе.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L54987):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-454)

  Источник: [H5Ppublic.h:8951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8951) · [H5Ppublic.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29c07613c78c3194).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55240)

  H5Pget_link_phase_change() запрашивает максимальное количество записей для компактной группы и минимальное количество ссылок, необходимое перед преобразованием группы в плотную форму.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55240):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-276)

  Источник: [H5Ppublic.h:8975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8975) · [H5Ppublic.h:9016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7f5d92168856da3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L54642)

  H5Pget_nlinks() извлекает максимальное разрешенное количество программных или пользовательских обходов ссылок, `nlinks`, прежде чем библиотека предположит, что она нашла цикл, и прервет обход. Это значение извлекается из списка свойств доступа к ссылке plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L54642):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nlinks(input_plist_id input_nlinks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-889)

  Источник: [H5Ppublic.h:9491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9491) · [H5Ppublic.h:9517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56cead3c54be6533).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L52928)

  H5Pget_object_flush_cb() получает определяемую пользователем callback, которая установлена в списке свойств доступа к файлу fapl_id и хранится в parameter `func.`. callback вызывается всякий раз, когда в файле происходит очистка object. Эта процедура также получает пользовательские входные данные, которые передаются в callback в parameter udata.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L52928):**

  ```lm2
  document\hdf5\hdf5\H5Pget_object_flush_cb(input_plist_id input_func input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4590)

  Источник: [H5Ppublic.h:4068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4068) · [H5Ppublic.h:4097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4097)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9aebb393ab673dec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56060)

  H5Pset_attr_creation_order() устанавливает flag для отслеживания и индексации порядка создания атрибутов object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56060):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-275)

  Источник: [H5Pocpl.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L265) · [H5Ppublic.h:2349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_826f98536e523e06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56616)

  H5Pset_attr_phase_change() устанавливает пороговые значения для хранения атрибутов object. Эти пороговые значения определяют точку, в которой storage атрибутов меняется с компактного (т. е. хранения в заголовке object) на плотное (т. е. storage в heap и индексируется с помощью B-дерева).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56616):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-201)

  Источник: [H5Pocpl.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L181) · [H5Ppublic.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2399)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c757ac765130168b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L46619)

  H5Pset_char_encoding() устанавливает кодировку символов, используемую для имен ссылок (которые предоставляют имена, по которым ссылаются object) или атрибутов, созданных с помощью списка свойств plist_id.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L46619):**

  ```lm2
  document\hdf5\hdf5\H5Pset_char_encoding(input_plist_id input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pstrcpl.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=ru#line-137)

  Источник: [H5Pstrcpl.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pstrcpl.c#L127) · [H5Ppublic.h:9311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e9cca01ad5b3eba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56030)

  H5Pset_copy_object() устанавливает свойства в списке свойств копии object. `plist_id.` При копировании существующего object этот список свойств будет определять способ создания новой копии.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56030):**

  ```lm2
  document\hdf5\hdf5\H5Pset_copy_object(input_plist_id input_copy_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-607)

  Источник: [H5Pocpypl.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L587) · [H5Ppublic.h:9939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24936e715718d598).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56045)

  H5Pset_create_intermediate_group()

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56045):**

  ```lm2
  document\hdf5\hdf5\H5Pset_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plcpl.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=ru#line-136)

  Источник: [H5Plcpl.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plcpl.c#L123) · [H5Ppublic.h:8899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6ed654b45ae8bd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52119)

  H5Pset_dset_no_attrs_hint() устанавливает настройку подсказки об отсутствии атрибутов dataset для списка свойств создания dataset. `dcpl_id.` Заголовки object, созданные с помощью списка свойств создания dataset dcpl_id, будут минимизированы, если для boolean flag `minimize` установлено значение true. Установив для `minimize` значение true, библиотека ожидает, что в dataset не будут добавлены никакие атрибуты. Атрибуты можно добавлять, но они добавляются с сообщением продолжения, что может снизить производительность.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52119):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3665)

  Источник: [H5Pdcpl.c:3649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L3649) · [H5Ppublic.h:6535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0375ce4d97f2c832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L47199)

  H5Pset_efile_prefix() устанавливает префикс, используемый для поиска файлов необработанных данных для dataset, использующего внешнее storage. Этот префикс может указывать либо абсолютный, либо относительный путь к внешним файлам.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L47199):**

  ```lm2
  document\hdf5\hdf5\H5Pset_efile_prefix(input_dapl_id input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1404)

  Источник: [H5Pdapl.c:1386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdapl.c#L1386) · [H5Ppublic.h:7692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_70f7dedc6ba6e676).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55981)

  H5Pset_elink_acc_flags() указывает flag доступа к файлу, который будет использоваться для открытия целевого файла по внешней ссылке. Это обеспечивает доступ read-only к файлам, доступ к которым осуществляется по внешней ссылке в файле, открытом с доступом для записи, или наоборот.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55981):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_acc_flags(input_lapl_id input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1063)

  Источник: [H5Plapl.c:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1051) · [H5Ppublic.h:9518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6fb2b132569d5c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L46291)

  H5Pset_elink_cb() устанавливает пользовательскую callback обхода внешней ссылки в списке свойств доступа к ссылке. `lapl_id.` callback `func` должна соответствовать прототипу, указанному в #H5L_elink_traverse_t.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L46291):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_cb(input_lapl_id input_func input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1131)

  Источник: [H5Plapl.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L1119) · [H5Ppublic.h:9567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c992818349b2d73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L47525)

  H5Pset_elink_prefix() устанавливает префикс, который будет применяться к пути любых пройденных внешних ссылок. Префикс добавляется к имени файла, хранящемуся во внешней ссылке.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L47525):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_prefix(input_plist_id input_prefix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-923)

  Источник: [H5Plapl.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L911) · [H5Ppublic.h:9660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dbf4256a70f0ab19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L56581)

  H5Pset_est_link_info() вставляет два параметра в список свойств создания группы plist_id: предполагаемое количество ссылок, которые, как ожидается, будут вставлены в группу, созданную с помощью списка свойств, и предполагаемую среднюю длину этих имен ссылок.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L56581):**

  ```lm2
  document\hdf5\hdf5\H5Pset_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-323)

  Источник: [H5Pgcpl.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L305) · [H5Ppublic.h:9038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9038)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_86f657801139e82b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56070)

  H5Pset_link_creation_order() устанавливает flag для отслеживания и индексации ссылок в порядке создания в группах, созданных с помощью списка свойств создания группы (или файла) `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56070):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-411)

  Источник: [H5Pgcpl.c:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L401) · [H5Ppublic.h:9077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f41265b744e3efd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56627)

  H5Pset_link_phase_change() устанавливает максимальное количество записей для компактной группы и минимальное количество ссылок, которое можно разрешить перед преобразованием плотной группы обратно в компактный format.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56627):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-225)

  Источник: [H5Pgcpl.c:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L209) · [H5Ppublic.h:9136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e51fdea0ffb51acd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55386)

  H5Pset_nlinks() устанавливает максимальное разрешенное количество программных или пользовательских обходов ссылок, `nlinks`, прежде чем библиотека предположит, что она нашла цикл, и прервет обход. Это значение установлено в списке свойств доступа по ссылке `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55386):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nlinks(input_plist_id input_nlinks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Plapl.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-853)

  Источник: [H5Plapl.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Plapl.c#L834) · [H5Ppublic.h:9682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9682)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_213ddcf2100a0f5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L46131)

  {функция} \op_data_in{udata}

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           typedef herr_t (*H5F_flush_cb_t)(hid_t object_id, void *user_data)
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L46131):**

  ```lm2
  document\hdf5\hdf5\H5Pset_object_flush_cb(input_plist_id input_func input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4550)

  Источник: [H5Pfapl.c:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4539) · [H5Ppublic.h:5365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e34c9baf36bf234b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Параметры файла и его служебных структур

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Стратегия свободного места, размеры страниц/адресов и границы версий формата; флаги file locking задают поведение блокировок файла. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L53843)

  H5Pget_btree_ratios() возвращает коэффициенты разделения B-дерева для списка свойств передачи dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L53843):**

  ```lm2
  document\hdf5\hdf5\H5Pget_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1426)

  Источник: [H5Ppublic.h:7864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7864) · [H5Ppublic.h:7886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7886)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f58c7231eb35978c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L54459)

  H5Pget_core_write_tracking() извлекает информацию о функции отслеживания записи, используемой ядром VFD.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L54459):**

  ```lm2
  document\hdf5\hdf5\H5Pget_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDcore.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-545)

  Источник: [H5Ppublic.h:3447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3447) · [H5Ppublic.h:3485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3485)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_75b343dd9f8a63bc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L53936)

  H5Pget_family_offset() извлекает значение offset из списка свойств доступа к файлу `fapl_id`, чтобы пользовательское приложение могло получить file handle для низкоуровневого доступа к определенному member семейства файлов. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(), см. `VFLTN`).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L53936):**

  ```lm2
  document\hdf5\hdf5\H5Pget_family_offset(input_fapl_id input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2043)

  Источник: [H5Ppublic.h:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3628) · [H5Ppublic.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f3ab950d649881c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L52894)

  H5Pget_fclose_degree() возвращает текущую настройку свойства степени закрытия файла `degree` в списке свойств доступа к файлу `fapl_id.` Значение `degree` определяет, насколько агрессивно H5Fclose() обрабатывает object внутри файла, которые остаются открытыми, когда H5Fclose() вызывается для закрытия этого файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L52894):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fclose_degree(input_fapl_id input_degree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2510)

  Источник: [H5Ppublic.h:3649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3649) · [H5Ppublic.h:3669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89e9680aa4e9ff11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L54531)

  NULL, \TText{*buf_ptr_ptr} будет содержать pointer на копию исходного изображения, предоставленного при последнем вызове H5Pset_file_image() для предоставленного `fapl_id.`. Если исходное изображение не было установлено, \TText{*buf_ptr_ptr} будет `NULL.` H5Pget_file_image()  позволяет приложению получить копия образа файла, предназначенная для VFD для использования в качестве исходного содержимого файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L54531):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image(input_fapl_id input_buf_ptr_ptr input_buf_len_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3101)

  Источник: [H5Ppublic.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3670) · [H5Ppublic.h:3720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3720)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a074e753b3cbbc0c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L52657)

  H5Pget_file_image_callbacks() извлекает набор подпрограмм callback для работы с изображениями файлов, открытыми со списком свойств доступа к файлам fapl_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L52657):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3288)

  Источник: [H5Ppublic.h:3721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3721) · [H5Ppublic.h:3758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_287c58657d9d6b37).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L54425)

  H5Pget_file_locking() извлекает значения свойств блокировки файлов для списка свойств доступа к файлам, указанного `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L54425):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5047)

  Источник: [H5Ppublic.h:3759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3759) · [H5Ppublic.h:3775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_21210195f97935ac).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L52910)

  Сопоставляется с function H5Pget_file_space_strategy().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L52910):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space(input_plist_id input_strategy input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-659)

  Источник: [H5Ppublic.h:10586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10586) · [H5Ppublic.h:10605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10605)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ffe53412dcb6b21).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L52947)

  H5Pget_file_space_strategy() извлекает стратегию управления файловым пространством, состояние постоянного свободного пространства и пороговое значение в parameter `strategy`, `persist`  и порог соответственно.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L52947):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1282)

  Источник: [H5Ppublic.h:2858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2858) · [H5Ppublic.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f8e1758e068e562).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55015)

  H5Pget_istore_k() запрашивает 1/2 rank индексированного B-дерева storage.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55015):**

  ```lm2
  document\hdf5\hdf5\H5Pget_istore_k(input_plist_id input_ik)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-621)

  Источник: [H5Ppublic.h:2889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2889) · [H5Ppublic.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4685b696cb648e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L52996)

  H5Pget_libver_bounds() извлекает нижнюю и верхнюю границы версий выпуска библиотеки HDF5, которые косвенно определяют версии format object, используемые при создании object в файле.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L52996):**

  ```lm2
  document\hdf5\hdf5\H5Pget_libver_bounds(input_plist_id input_low input_high)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2887)

  Источник: [H5Ppublic.h:3798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3798) · [H5Ppublic.h:3828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c39c53deb33aea2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L54657)

  H5Pget_local_heap_size_hint() запрашивает список свойств создания группы, `plist_id`, на предмет ожидаемого размера локальной heap, \p size_hint, для групп исходного стиля, т. е. для групп стиля, использовавшегося до версии HDF5 1.8.0. . См. H5Pset_local_heap_size_hint() для дальнейшего обсуждения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L54657):**

  ```lm2
  document\hdf5\hdf5\H5Pget_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-183)

  Источник: [H5Ppublic.h:9018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9018) · [H5Ppublic.h:9037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9037)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2af0cfec745332a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L52744)

  H5Pget_multi_type() извлекает type настройки данных из списка свойств доступа к файлу или передачи данных. `fapl_id.` Это позволяет пользовательскому приложению указывать type данных, к которым приложение желает получить доступ, чтобы приложение могло получить file handle для низкоуровневого доступа к конкретному member набора файлов MULTI, в которых хранится этот type данных. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); дополнительную информацию см. в документации по виртуальному файловому уровню.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L52744):**

  ```lm2
  document\hdf5\hdf5\H5Pget_multi_type(input_fapl_id input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2113)

  Источник: [H5Ppublic.h:4035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4035) · [H5Ppublic.h:4067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f647fa0f13637ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55157)

  H5Pget_relax_file_integrity_checks() извлекает значение ослабленной проверки целостности файла в `flags` для списка свойств доступа к файлу, указанного в `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55157):**

  ```lm2
  document\hdf5\hdf5\H5Pget_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6481)

  Источник: [H5Ppublic.h:5867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5867) · [H5Ppublic.h:5884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5884)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bac587d46e3a6406).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L56517)

  H5Pget_shared_mesg_index() извлекает type сообщения и настройки минимального размера сообщения из списка свойств создания файла `plist_id` для index сообщения заголовка общего object, указанного `index_num.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L56517):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-869)

  Источник: [H5Ppublic.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2913) · [H5Ppublic.h:2944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17c49682dc2541da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55030)

  H5Pget_shared_mesg_nindexes() извлекает количество index сообщений заголовка общего object в указанном списке свойств создания файла `plist_id.`

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55030):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-778)

  Источник: [H5Ppublic.h:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2946) · [H5Ppublic.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53a49e4d3cebb185).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55259)

  H5Pget_shared_mesg_phase_change() извлекает пороговые значения для хранения index сообщений заголовка общего object в файле. Эти пороговые значения фазового изменения определяют точку, в которой механизм хранения index переходит от более компактного format списка к более ориентированному на производительность format B-дерева и наоборот.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55259):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1144)

  Источник: [H5Ppublic.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2969) · [H5Ppublic.h:3003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b56f7c4d26632f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L54723)

  H5Pget_sizes() извлекает размер offset и длин, используемых в файле HDF5. Эта function действительна только для списков свойств создания файлов.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L54723):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-441)

  Источник: [H5Ppublic.h:3004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3004) · [H5Ppublic.h:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_438dacedbc17f2b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L53958)

  H5Pget_small_data_block_size() извлекает текущие настройки размера небольшого блока данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L53958):**

  ```lm2
  document\hdf5\hdf5\H5Pget_small_data_block_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2719)

  Источник: [H5Ppublic.h:4146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4146) · [H5Ppublic.h:4164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4164)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7fe56921787dc521).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55213)

  H5Pget_sym_k() извлекает размер B-дерева таблицы символов 1/2 rank и конечного узла таблицы символов 1/2 size.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55213):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sym_k(input_plist_id input_ik input_lk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-539)

  Источник: [H5Ppublic.h:3026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3026) · [H5Ppublic.h:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3058)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e0ea80df1f444e1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54013)

  H5Pget_userblock() извлекает размер пользовательского блока в списке свойств создания файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54013):**

  ```lm2
  document\hdf5\hdf5\H5Pget_userblock(input_plist_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-357)

  Источник: [H5Ppublic.h:3059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3059) · [H5Ppublic.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3075)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_416ded0b4a87d470).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L50865)

  H5Pset_btree_ratios() устанавливает коэффициенты разделения B-дерева для списка свойств передачи dataset. Коэффициенты разделения определяют, какой процент детей попадает в первый узел, когда узел разделяется.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L50865):**

  ```lm2
  document\hdf5\hdf5\H5Pset_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1472)

  Источник: [H5Pdxpl.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1454) · [H5Ppublic.h:8070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8070)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bb41d8c968fb3d57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L52348)

  Когда файл создается или открывается для записи с помощью основного драйвера виртуального файла (VFD) с включенной опцией резервного хранилища, основной драйвер можно настроить на отслеживание изменений в файле и запись только измененных byte.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L52348):**

  ```lm2
  document\hdf5\hdf5\H5Pset_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5FDcore.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-498)

  Источник: [H5FDcore.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5FDcore.c#L487) · [H5Ppublic.h:4331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4331)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b9405339125ec92).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L51686)

  H5Pset_family_offset() устанавливает свойство offset в списке свойств доступа к файлу `fapl_id`, чтобы пользовательское приложение могло получить file handle для низкоуровневого доступа к определенному member семейства файлов. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); см. `VFLTN`).

  **Результат:** \herr_t

  Успех: Неотрицательное значение.
  Неудача: отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L51686):**

  ```lm2
  document\hdf5\hdf5\H5Pset_family_offset(input_fapl_id input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2009)

  Источник: [H5Pfapl.c:1996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L1996) · [H5Ppublic.h:4574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ad24e63be792eae9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46096)

  H5Pset_fclose_degree() устанавливает степень свойства степени закрытия файла в списке свойств доступа к файлу `fapl_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46096):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fclose_degree(input_fapl_id input_degree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2481)

  Источник: [H5Pfapl.c:2471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2471) · [H5Ppublic.h:4606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_59fc5087e6e0437a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L53350)

  H5Pset_file_image() позволяет приложению предоставить образ файла, который будет использоваться в качестве исходного содержимого файла. Вызов H5Pset_file_image() создает копию buffer, указанного в buf_ptr, размером `buf_len.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L53350):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image(input_fapl_id input_buf_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2989)

  Источник: [H5Pfapl.c:2978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2978) · [H5Ppublic.h:4667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f70b8dabc76cf890).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L52669)

  H5Pset_file_image_callbacks() устанавливает callback для работы с изображениями файлов в memory.

  **Результат:** \herr_t \n
  **Режимы сбоя**: из-за взаимодействия между этой function и H5Pset_file_image() и H5Pget_file_image(),
  H5Pset_file_image_callbacks()  произойдет сбой, если изображение файла уже установлено в списке свойств доступа к целевому файлу, `fapl_id.`.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L52669):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3186)

  Источник: [H5Pfapl.c:3172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L3172) · [H5Ppublic.h:4715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4715)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_863d23647d694f79).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L52328)

  H5Pset_file_locking() переопределяет настройку flag блокировки файла по умолчанию, которая была установлена при настройке библиотеки.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L52328):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5009)

  Источник: [H5Pfapl.c:4990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4990) · [H5Ppublic.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4883)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3f26c1f44d2726f5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46114)

  Сопоставляется с function H5Pset_file_space_strategy().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46114):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space(input_plist_id input_strategy input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-525)

  Источник: [H5Pdeprec.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L515) · [H5Ppublic.h:10564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10564)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90c4169272d8a2f4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L46152)

  H5Pset_file_space_strategy() устанавливает стратегию обработки файлового пространства, определяет наличие или отсутствие свободного пространства (`persist`) и устанавливает размер раздела свободного пространства `threshold` в списке свойств создания файла `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L46152):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1215)

  Источник: [H5Pfcpl.c:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1201) · [H5Ppublic.h:3100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3100)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_353a0bfb61fec799).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56099)

  H5Pset_istore_k() устанавливает размер parameter, используемого для управления B-деревьями для индексации фрагментированных dataset. Эта function действительна только для списков свойств создания файлов.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56099):**

  ```lm2
  document\hdf5\hdf5\H5Pset_istore_k(input_plist_id input_ik)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-577)

  Источник: [H5Pfcpl.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L565) · [H5Ppublic.h:3137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3137)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e2d04ba52557a77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46187)

  H5Pset_libver_bounds() управляет диапазоном версий библиотеки, которые будут использоваться при создании object в файле. Версии format object определяются косвенно из версий выпуска библиотеки, указанных в вызове.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46187):**

  ```lm2
  document\hdf5\hdf5\H5Pset_libver_bounds(input_plist_id input_low input_high)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2842)

  Источник: [H5Pfapl.c:2740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2740) · [H5Ppublic.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffc647897216f222).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55403)

  H5Pset_local_heap_size_hint() используется с группами HDF5 оригинального стиля (см. «Мотивация» ниже) для указания ожидаемого максимального размера локальной heap size_hint для групп, созданных с помощью списка свойств создания группы `plist_id.`. Библиотека HDF5 затем использует \p size_hint для выделения непрерывное локальное пространство heap в файле для каждой группы, созданной с помощью `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           size_hint = max_number_of_group_members  *
                       (average_length_of_group_member_link_names + 2)
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55403):**

  ```lm2
  document\hdf5\hdf5\H5Pset_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pgcpl.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-145)

  Источник: [H5Pgcpl.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pgcpl.c#L135) · [H5Ppublic.h:9169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c32dd2eb6d02c2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46030)

  H5Pset_multi_type() устанавливает свойство \Emph{type данных} в списке свойств доступа к файлам. `fapl_id.` Этот параметр позволяет пользовательскому приложению указать type данных, к которым приложение желает получить доступ, чтобы приложение могло получить file handle для низкоуровневого доступа к конкретному member набора файлов \TText{MULTI}, в которых хранится этот type данных. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); см. `VFLTN`.

  **Результат:** \herr_t

  Успех: Неотрицательное значение.
  Неудача: отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46030):**

  ```lm2
  document\hdf5\hdf5\H5Pset_multi_type(input_fapl_id input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2079)

  Источник: [H5Pfapl.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2066) · [H5Ppublic.h:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d41e8fc8a8f3cbf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56230)

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS подавляет проверки целостности для обнаружения необычно высоких значений количества неиспользуемых bit в class числовых datatype (H5T_INTEGER, H5T_FLOAT,  и H5T_BITFIELD). Проверки целостности запускаются, когда точность datatype (т. е. количество bit, содержащих фактические данные) меньше половины размера datatype, а размер datatype превышает 1 byte. Например, datatype с точностью до bit 15 и размером в byte 4 (т. е. bit 32) выдаст ошибку, но datatype с bit точности 17 и размером в byte 4 не выдаст ошибку, а datatype с точностью до bit 1, 2,  или 3 и размер byte 1 выдают ошибку. #H5F_RFIC_ALL ослабляет все вышеописанные проверки целостности.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56230):**

  ```lm2
  document\hdf5\hdf5\H5Pset_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6446)

  Источник: [H5Pfapl.c:6434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6434) · [H5Ppublic.h:5813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5813)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c3960ce5564e2300).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L56685)

  H5Pset_shared_mesg_index() используется для настройки указанного index сообщения заголовка общего object, установки type сообщений, которые могут храниться в index, и минимального размера каждого сообщения.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L56685):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-811)

  Источник: [H5Pfcpl.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L796) · [H5Ppublic.h:3167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c03c7cf64b7224cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56130)

  H5Pset_shared_mesg_nindexes() устанавливает количество index сообщений заголовка общего object в указанном списке свойств создания файла.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56130):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-744)

  Источник: [H5Pfcpl.c:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L727) · [H5Ppublic.h:3236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3d33fad551214512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56647)

  H5Pset_shared_mesg_phase_change() устанавливает пороговые значения для хранения index сообщений заголовка общего object в файле. Эти пороговые значения фазового изменения определяют точку, в которой механизм хранения index переходит от более компактного format списка к более ориентированному на производительность format B-дерева и наоборот.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L56647):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1095)

  Источник: [H5Pfcpl.c:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L1078) · [H5Ppublic.h:3268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_66dad18b22368059).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L55715)

  H5Pset_sizes() устанавливает размер offset и длины в byte, используемых для адресации object в файле HDF5. Эта function действительна только для списков свойств создания файлов. При передаче значения 0 для одного из parameter сохраняется текущее значение. Значение по умолчанию для обоих значений такое же, как sizeof(hsize_t) в библиотеке (обычно 8 byte). В настоящее время допустимыми значениями являются 2, 4, 8  и 16.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L55715):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-389)

  Источник: [H5Pfcpl.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L377) · [H5Ppublic.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef022c151ac168c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L51712)

  H5Pset_small_data_block_size() резервирует блоки по byte `size` для непрерывного хранения части необработанных данных dataset \Emph{small}. Затем библиотека HDF5 записывает необработанные данные из небольших dataset в это зарезервированное пространство, тем самым уменьшая ненужные разрывы внутри блоков метаданных и улучшая производительность ввода-вывода.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L51712):**

  ```lm2
  document\hdf5\hdf5\H5Pset_small_data_block_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2689)

  Источник: [H5Pfapl.c:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2669) · [H5Ppublic.h:5433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f650708bdb647574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L56597)

  H5Pset_sym_k() устанавливает размер parameter, используемых для управления узлами таблицы символов.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L56597):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sym_k(input_plist_id input_ik input_lk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-495)

  Источник: [H5Pfcpl.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L472) · [H5Ppublic.h:3328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aecf46cf342dba29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L51773)

  H5Pset_userblock() устанавливает размер пользовательского блока списка свойств создания файла. Размер пользовательского блока по умолчанию — 0; ему может быть присвоена любая степень 2, равная 512 или выше (512, 1024, 2048, etc.).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L51773):**

  ```lm2
  document\hdf5\hdf5\H5Pset_userblock(input_plist_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfcpl.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-314)

  Источник: [H5Pfcpl.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfcpl.c#L303) · [H5Ppublic.h:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e207fb04d5a4fd1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Преобразование и передача данных

| Аргументы | Назначение и использование |
| --- | --- |
| `dims` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | Выражение преобразования данных, граница вызова append-callback и аллокаторы variable-length данных с их состоянием; selection_io_mode выбирает способ I/O выборки. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55064)

  Мотивация: Пользователь может запросить выполнение выбора ввода-вывода через список свойств передачи данных (DXPL). Это можно использовать для включения коллективного ввода-вывода с преобразованием type или для пользовательских VFD, которые поддерживают векторный или выборочный ввод-вывод. Однако существуют условия, при которых HDF5 может отказаться от выбора или векторного ввода-вывода и вместо этого выполнить устаревший (скалярный) ввод-вывод. Эта function позволяет пользователю определить, какой type или type ввода-вывода были фактически выполнены.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55064):**

  ```lm2
  document\hdf5\hdf5\H5Pget_actual_selection_io_mode(input_plist_id input_actual_selection_io_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2474)

  Источник: [H5Ppublic.h:8706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8706) · [H5Ppublic.h:8759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30d87e7967f1f1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L56379)

  H5Pget_append_flush() получает следующую информацию из списка свойств доступа к dataset, `dapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L56379):**

  ```lm2
  document\hdf5\hdf5\H5Pget_append_flush(input_dapl_id input_dims input_boundary input_func input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1352)

  Источник: [H5Ppublic.h:7310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7310) · [H5Ppublic.h:7341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78bc168b870d169e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L53554)

  H5Pget_data_transform() извлекает выражение преобразования данных, ранее установленное в списке свойств передачи dataset `plist_id` с помощью H5Pset_data_transform().

  **Результат:** Успех: размер выражения преобразования. Неудача: отрицательное значение.

  **Форма вызова [`H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L53554):**

  ```lm2
  document\hdf5\hdf5\H5Pget_data_transform(input_plist_id input_expression input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1042)

  Источник: [H5Ppublic.h:7911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7911) · [H5Ppublic.h:7948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_208e6134bdfdc7bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L42545)

  H5Pget_edc_check() запрашивает список свойств передачи dataset `plist`, чтобы определить, включено ли обнаружение ошибок для операций чтения данных.

  **Результат:** Возвращает `H5Z_ENABLE_EDC` или `H5Z_DISABLE_EDC` в случае успеха; в противном случае возвращает отрицательное значение.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L42545):**

  ```lm2
  document\hdf5\hdf5\H5Pget_edc_check(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1288)

  Источник: [H5Pdxpl.c:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1275) · [H5Ppublic.h:7949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7949)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56adafcf48f1dc97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L54606)

  H5Pget_hyper_vector_size() извлекает количество векторов ввода-вывода, которые необходимо накопить в memory перед их передачей на нижние уровни библиотеки HDF5 для чтения или записи фактических данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L54606):**

  ```lm2
  document\hdf5\hdf5\H5Pget_hyper_vector_size(input_fapl_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1669)

  Источник: [H5Ppublic.h:7968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7968) · [H5Ppublic.h:7990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_da7a3a271905f1d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L54314)

  H5Pget_io_threads() получает свойство "I/O threads enabled" из списка свойств передачи dataset. `plist_id.` Это свойство определяет, разрешено ли библиотеке использовать внутреннюю многопоточность для ускорения ввода-вывода. Значение по умолчанию для io_threads_enabled — true. Однако внутренняя многопоточность должна быть включена с помощью H5TSset_internal_threads(), прежде чем библиотека сможет использовать thread для ускорения ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L54314):**

  ```lm2
  document\hdf5\hdf5\H5Pget_io_threads(input_plist_id input_io_threads_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2672)

  Источник: [H5Ppublic.h:8840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8840) · [H5Ppublic.h:8865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8865)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c0b4370b58ca3421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L54354)

  H5Pget_modify_write_buf() получает свойство "modify write buffer" из списка свойств передачи dataset `plist_id.`. Это свойство определяет, разрешено ли библиотеке изменять содержимое buffer записи, передаваемых в программы HDF5 API , которым передается plist_id. Значение по умолчанию для modify_write_buf — false.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L54354):**

  ```lm2
  document\hdf5\hdf5\H5Pget_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2604)

  Источник: [H5Ppublic.h:8790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8790) · [H5Ppublic.h:8810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d6fb1133debf9b2a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55081)

  Мотивация: пользователь может запросить выполнение выбора ввода-вывода через список свойств передачи данных (DXPL). Это можно использовать для включения коллективного ввода-вывода с преобразованием type или для пользовательских VFD, которые поддерживают векторный или выборочный ввод-вывод. Однако существуют условия, при которых HDF5 может отказаться от выбора или векторного ввода-вывода и вместо этого выполнить устаревший (скалярный) ввод-вывод.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55081):**

  ```lm2
  document\hdf5\hdf5\H5Pget_no_selection_io_cause(input_plist_id input_no_selection_io_cause)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2442)

  Источник: [H5Ppublic.h:8644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8644) · [H5Ppublic.h:8704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d6b151632f7ce192).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L42655)

  H5Pget_preserve() проверяет состояние списка свойств передачи dataset.

  **Результат:** Возвращает 1 или 0 в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: правда или ложь

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L42655):**

  ```lm2
  document\hdf5\hdf5\H5Pget_preserve(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1216)

  Источник: [H5Pdxpl.c:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1204) · [H5Ppublic.h:7991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aef44ab37d6c0e60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L52571)

  H5Pget_selection_io() запрашивает выбранный режим ввода-вывода, установленный в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L52571):**

  ```lm2
  document\hdf5\hdf5\H5Pget_selection_io(input_plist_id input_selection_io_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2412)

  Источник: [H5Ppublic.h:8617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8617) · [H5Ppublic.h:8642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9562cfdc570161f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53173)

  H5Pget_type_conv_cb() получает пользовательскую callback преобразования datatype `op` в списке свойств передачи dataset dxpl_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53173):**

  ```lm2
  document\hdf5\hdf5\H5Pget_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1389)

  Источник: [H5Ppublic.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8016) · [H5Ppublic.h:8043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8043)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5bc4c8f1acfa77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53068)

  H5Pget_vlen_mem_manager() — это function-компаньон H5Pset_vlen_mem_manager(), возвращающая parameter, установленные этой function.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53068):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1588)

  Источник: [H5Ppublic.h:8044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8044) · [H5Ppublic.h:8068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4dd76efb5a2cfdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L56359)

  H5Pset_append_flush() устанавливает следующие два действия для dataset, связанного со списком свойств доступа к dataset `dapl_id`:

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L56359):**

  ```lm2
  document\hdf5\hdf5\H5Pset_append_flush(input_dapl_id input_ndims input_boundary input_func input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdapl.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1291)

  Источник: [H5Ppublic.h:7496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7496) · [H5Ppublic.h:7570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L7570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec50b40c654f475b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L47464)

  H5Pset_data_transform() устанавливает преобразование данных, которое будет использоваться для чтения и записи данных. Эта function работает со списком свойств передачи dataset `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L47464):**

  ```lm2
  document\hdf5\hdf5\H5Pset_data_transform(input_plist_id input_expression)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-982)

  Источник: [H5Pdxpl.c:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L972) · [H5Ppublic.h:8147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b03adc77640e8b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L46778)

  H5Pset_edc_check() устанавливает список свойств передачи dataset `plist`, чтобы включить или отключить обнаружение ошибок при чтении данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L46778):**

  ```lm2
  document\hdf5\hdf5\H5Pset_edc_check(input_plist_id input_check)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1252)

  Источник: [H5Pdxpl.c:1239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1239) · [H5Ppublic.h:8181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b00e2c73e3459964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55419)

  H5Pset_hyper_vector_size() устанавливает количество векторов ввода-вывода, которые должны накапливаться в memory перед их передачей на нижние уровни библиотеки HDF5 для чтения или записи фактических данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55419):**

  ```lm2
  document\hdf5\hdf5\H5Pset_hyper_vector_size(input_plist_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1636)

  Источник: [H5Pdxpl.c:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1617) · [H5Ppublic.h:8259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cef8a020540d0c95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52217)

  H5Pset_io_threads() устанавливает, разрешено ли библиотеке использовать внутреннюю многопоточность для ускорения ввода-вывода. По умолчанию для этого параметра установлено значение true. Однако внутренняя многопоточность должна быть включена с помощью H5TSset_internal_threads(), прежде чем библиотека сможет использовать thread для ускорения ввода-вывода. H5Pset_io_threads() можно использовать для отключения этого ускорения для конкретной операции, даже если внутренняя обработка thread включена глобально.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52217):**

  ```lm2
  document\hdf5\hdf5\H5Pset_io_threads(input_plist_id input_io_threads_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2637)

  Источник: [H5Pdxpl.c:2625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2625) · [H5Ppublic.h:8813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8813)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64e71f9f59f500e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52260)

  H5Pset_modify_write_buf() устанавливает, разрешено ли библиотеке изменять содержимое buffer записи, передаваемых в HDF5 API , которым передается список свойств передачи dataset `plist_id.`. Значение по умолчанию для modify_write_buf — false.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52260):**

  ```lm2
  document\hdf5\hdf5\H5Pset_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2571)

  Источник: [H5Pdxpl.c:2559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2559) · [H5Ppublic.h:8761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64a0928f498b7909).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L52274)

  H5Pset_preserve() устанавливает статус списка свойств передачи dataset на 1 или `0.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L52274):**

  ```lm2
  document\hdf5\hdf5\H5Pset_preserve(input_plist_id input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1183)

  Источник: [H5Pdxpl.c:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1169) · [H5Ppublic.h:8292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3e9a48fb1c37fc6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L45884)

  H5Pset_selection_io() устанавливает выбранный режим ввода-вывода selection_io_mode в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L45884):**

  ```lm2
  document\hdf5\hdf5\H5Pset_selection_io(input_plist_id input_selection_io_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2375)

  Источник: [H5Pdxpl.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2360) · [H5Ppublic.h:8574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4e0ee7270c47c0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L46603)

  H5Pset_type_conv_cb() устанавливает определяемую пользователем callback преобразования datatype `op` в списке свойств передачи dataset \p dxpl_id

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L46603):**

  ```lm2
  document\hdf5\hdf5\H5Pset_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1354)

  Источник: [H5Pdxpl.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1342) · [H5Ppublic.h:8321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c3ca7201f92b1ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L46315)

  H5Pset_vlen_mem_manager() устанавливает диспетчер memory для выделения datatype переменной длины в H5Dread() и освобождает в H5Dvlen_reclaim().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L46315):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1558)

  Источник: [H5Pdxpl.c:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L1541) · [H5Ppublic.h:8351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04499cd5f28d9be4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Параметры коннектора и поиска типов

| Аргументы | Назначение и использование |
| --- | --- |
| `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | VOL-коннектор и его настройки; path задаёт путь поиска уже именованного типа, cap_flags получает доступные возможности. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L47510)

  H5Padd_merge_committed_dtype_path() добавляет путь `path`, который указывает на зафиксированный datatype, в текущий список предлагаемых путей, хранящихся в списке свойств копирования object plist_id. Поиск, описанный в следующем абзаце, эффективен только в том случае, если #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG включен в списке свойств копирования object с помощью H5Pset_copy_object().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L47510):**

  ```lm2
  document\hdf5\hdf5\H5Padd_merge_committed_dtype_path(input_plist_id input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-680)

  Источник: [H5Pocpypl.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L661) · [H5Ppublic.h:9710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90e7be70fc7a9cf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L42590)

  H5Pfree_merge_committed_dtype_paths() очищает предложенные пути, хранящиеся в списке свойств копирования object. `plist_id.` Это предложенные пути, ранее установленные с помощью H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L42590):**

  ```lm2
  document\hdf5\hdf5\H5Pfree_merge_committed_dtype_paths(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-739)

  Источник: [H5Pocpypl.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L724) · [H5Ppublic.h:9825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_258ab2f880f6f733).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53138)

  H5Pget_mcdt_search_cb() извлекает определяемую пользователем callback и пользовательские данные, которые установлены с помощью H5Pset_mcdt_search_cb() в списке свойств копирования object plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53138):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-829)

  Источник: [H5Ppublic.h:9901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9901) · [H5Ppublic.h:9938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9938)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_564b0df34feea6b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55143)

  H5Pget_vol_cap_flags() запрашивает текущую информацию о соединителе VOL для FAPL, чтобы получить flag возможностей для stack соединителей VOL, которые будут использоваться в операции открытия или создания файла, использующей этот FAPL.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55143):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_cap_flags(input_plist_id input_cap_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6204)

  Источник: [H5Pfapl.c:6179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6179) · [H5Ppublic.h:5491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5491)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d85fd4d326c85785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L53888)

  H5Pget_vol_id() возвращает идентификатор соединителя VOL `vol_id` для списка свойств доступа к файлу `plist_id.`. Этот идентификатор следует закрыть с помощью H5VLclose().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L53888):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_id(input_plist_id input_vol_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6097)

  Источник: [H5Ppublic.h:4165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4165) · [H5Ppublic.h:4182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca5e3244b7a679da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L54474)

  H5Pget_vol_info() возвращает копию информации VOL `vol_info` для соединителя, указанного в списке свойств доступа к файлу plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L54474):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_info(input_plist_id input_vol_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6142)

  Источник: [H5Ppublic.h:4183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4183) · [H5Ppublic.h:4200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef04b151d356ba27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L46334)

  H5Pset_mcdt_search_cb() позволяет приложению установить callback `func`, которая будет вызываться перед поиском в целевом файле соответствующего зафиксированного datatype. Процесс глобального поиска по умолчанию описан в H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L46334):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpypl.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-784)

  Источник: [H5Pocpypl.c:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpypl.c#L766) · [H5Ppublic.h:10032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffd6160550b5b392).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51061)

  H5Pset_vol() устанавливает соединитель VOL `new_vol_id` для списка свойств доступа к файлу `plist_id`, используя информацию (optional) VOL  в new_vol_info.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51061):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vol(input_plist_id input_new_vol_id input_new_vol_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:6063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6063)

  Источник: [H5Pfapl.c:6051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L6051) · [H5Ppublic.h:5471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49df97fd8599ac14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Классы, списки и остальные параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | Класс property list, имя/размер/значение свойства и callbacks его жизненного цикла. Default value используется при создании свойства. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L42574)

  -------------------------------------------------------------------------- Имя H5Pclose
  Цель Процедура закрытия списка свойств. Использование herr_t H5Pclose(plist_id) hid_t plist_id; IN: Список свойств для закрытия Результат Возвращает неотрицательное значение в случае успеха, отрицательное в случае сбоя. описание Закрывает список свойств. Если для class списка свойств существует callback 'close', он вызывается перед уничтожением списка свойств. Если callback 'close' существуют для каких-либо отдельных свойств в списке свойств, они вызываются после callback class 'close'.

  **Форма вызова [`H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L42574):**

  ```lm2
  document\hdf5\hdf5\H5Pclose(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1457)

  Источник: [H5P.c:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1435) · [H5Ppublic.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_648d2bc8c02e13c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L42581)

  -------------------------------------------------------------------------- NAME H5Pclose_class  Цель Закрыть class списка свойств. USAGE herr_t H5Pclose_class(cls_id) hid_t cls_id; IN: Список свойств class ID в class

  **Форма вызова [`H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L42581):**

  ```lm2
  document\hdf5\hdf5\H5Pclose_class(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1588)

  Источник: [H5P.c:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1569) · [H5Ppublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e1113bfb39ed298b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L42492)

  -------------------------------------------------------------------------- NAME Цель H5Pcopy Процедура копирования списка свойств или class USAGE hid_t H5Pcopy(id) hid_t id; IN: Список свойств или class ID для копирования RETURNS Успех: действительный список свойств ID в случае успеха (неотрицательный) Ошибка: H5I_INVALID_HID (отрицательное) описание Скопируйте список свойств или class и верните ID. Эта процедура вызывает callback class 'copy' после вызова любого callback свойства 'copy' (при условии, что все callback свойства 'copy' возвращаются успешно).

  **Форма вызова [`H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L42492):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-88)

  Источник: [H5P.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L66) · [H5Ppublic.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3105c0ef8aae735b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L50958)

  H5Pcopy_prop() копирует свойство из одного списка свойств или class в другой.

  **Результат:** \herr_t

  **Форма вызова [`H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L50958):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy_prop(input_dst_id input_src_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1355)

  Источник: [H5P.c:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1316) · [H5Ppublic.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d826394c0d4a9ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L41657)

  1.12.0 Был добавлен class списка свойств #H5P_VOL_INITIALIZE. 1.8.15 Для каждого class было добавлено имя class, возвращаемое функцией H5Pget_class_name(). Обновлен список возможных значений Фортрана. 1.8.0 В этом выпуске были добавлены следующие class списка свойств: #H5P_DATASET_ACCESS, #H5P_GROUP_CREATE, #H5P_GROUP_ACCESS, #H5P_DATATYPE_CREATE, #H5P_DATATYPE_ACCESS, #H5P_ATTRIBUTE_CREATE.

  **Форма вызова [`H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L41657):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate(input_cls_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-228)

  Источник: [H5P.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L205) · [H5Ppublic.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c00e08f4144aae1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L47631)

  H5Pcreate_class() регистрирует новый class списка свойств в библиотеке. Новый class списка свойств может наследовать существующий class списка свойств `parent` или может быть производным от «пустого» class по умолчанию NULL. Новые class с унаследованными свойствами от существующих class не могут удалять эти существующие свойства, а только добавлять или удалять свои собственные свойства class. class списка свойств, определенные и поддерживаемые в дистрибутиве библиотеки HDF5, перечислены и кратко описаны в H5Pcreate(). function `create`, `copy`, `close`  вызываются, когда список свойств нового class создается, копируется или закрывается соответственно.

  **Результат:** \hid_t{class списка свойств}

  **Форма вызова [`H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L47631):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate_class(input_parent input_name input_create input_create_data input_copy input_copy_data input_close input_close_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-164)

  Источник: [H5P.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L129) · [H5Ppublic.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22b3aa43a6a13bcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L41461)

  Учитывая описание двоичного списка свойств в buffer, H5Pdecode() реконструирует список свойств HDF5 и возвращает идентификатор нового списка свойств. Двоичное описание списка свойств кодируется с помощью H5Pencode().

  **Результат:** \hid_ti{object}

  **Форма вызова [`H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L41461):**

  ```lm2
  document\hdf5\hdf5\H5Pdecode(input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-858)

  Источник: [H5P.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L834) · [H5Ppublic.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3bb03368c0905dea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L53291)

  H5Pencode1() кодирует список свойств `plist_id` в двоичный buffer `buf.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L53291):**

  ```lm2
  document\hdf5\hdf5\H5Pencode1(input_plist_id input_buf input_nalloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-491)

  Источник: [H5Pdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L469) · [H5Ppublic.h:10378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10378)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e7d0bbf501b7a161).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L53332)

  H5Pencode2() кодирует список свойств `plist_id` в двоичный buffer `buf` в соответствии с настройкой format файла, указанной в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L53332):**

  ```lm2
  document\hdf5\hdf5\H5Pencode2(input_plist_id input_buf input_nalloc input_fapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-811)

  Источник: [H5P.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L786) · [H5Ppublic.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6c848cdd7d35a39b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L42126)

  H5Pequal() сравнивает два списка или class свойств, чтобы определить, равны ли они друг другу.

  **Результат:** \htri_t

  **Форма вызова [`H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L42126):**

  ```lm2
  document\hdf5\hdf5\H5Pequal(input_id1 input_id2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1002)

  Источник: [H5P.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L981) · [H5Ppublic.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_14ff1ef5a7afaecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L47493)

  H5Pexist() определяет, существует ли свойство в списке свойств или class.

  **Результат:** \htri_t

  **Форма вызова [`H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L47493):**

  ```lm2
  document\hdf5\hdf5\H5Pexist(input_plist_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-689)

  Источник: [H5P.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L666) · [H5Ppublic.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4eb7059e5eba4337).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50062)

  H5Pget() извлекает копию значения свойства в списке свойств. Если для этого свойства зарегистрирована подпрограмма callback `get`, копия значения свойства сначала будет передана в эту подпрограмму, и любые изменения в копии значения будут использоваться при возврате значения свойства из этой подпрограммы.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50062):**

  ```lm2
  document\hdf5\hdf5\H5Pget(input_plist_id input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1245)

  Источник: [H5Ppublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1001) · [H5Ppublic.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_713ed1b627359a10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L42498)

  1.6.0 type возвращаемого значения изменен в этом выпуске.

  **Пример из документации:**

  ```c
           plist_class_id = H5Pget_class (dsetA_plist);

           if H5Pequal (plist_class_id, H5P_OBJECT_CREATE) = true;
               [ H5P_OBJECT_CREATE is the property list class    ]
               [ returned by H5Pget_class.                        ]

           else if H5Pequal (plist_class_id, H5P_DATASET_CREATE) = true;
               [ H5P_DATASET_CREATE is the property list class.  ]

           else if H5Pequal (plist_class_id, H5P_DATASET_XFER) = true;
               [ H5P_DATASET_XFER is the property list class.    ]

           .
           .   [ Continuing the iteration until a match is found. ]
           .
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L42498):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-893)

  Источник: [H5P.c:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L872) · [H5Ppublic.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00d70399d9c5af5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L42479)

  ------------------------------------------------------------------------- NAME H5Pget_class_name function Процедура для запроса имени class списка универсальных свойств USAGE char *H5Pget_class_name(pclass_id) hid_t pclass_id; IN: Property class для запроса RETURNS Успех: pointer на выделенную string, содержащую имя class. Ошибка: NULL описание Эта процедура извлекает имя class списка универсальных свойств. Для успешных вызовов pointer на имя должен быть освобожден пользователем.

  **Форма вызова [`H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L42479):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_name(input_pclass_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1499)

  Источник: [H5P.c:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1478) · [H5Ppublic.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2edbbc46d1dc2f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L42466)

  ------------------------------------------------------------------------- NAME H5Pget_class_parent function для запроса родительского class универсального class свойств USAGE hid_t H5Pget_class_parent(pclass_id) hid_t pclass_id; IN: Property class для запроса RETURNS Успех: ID object родительского class Ошибка: H5I_INVALID_HID (отрицательное) описание Эта процедура получает ID для родительский class class свойств.

  **Форма вызова [`H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L42466):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_parent(input_pclass_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1538)

  Источник: [H5P.c:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1518) · [H5Ppublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb571e30a8640091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54222)

  cache метаданных библиотеки довольно консервативен в отношении хранения метаданных object HDF5 (заголовков object, structure index фрагментов и т. д.), что может привести к увеличению размера cache, что приведет к нехватке memory в приложении или системе. Если свойство "evict on close" включено, все метаданные object будут немедленно удалены из cache, если на него не ссылается какой-либо другой открытый object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54222):**

  ```lm2
  document\hdf5\hdf5\H5Pget_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4968)

  Источник: [H5Ppublic.h:3601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3601) · [H5Ppublic.h:3627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9aa4dc8c74086344).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L54893)

  H5Pget_gc_references() возвращает текущее значение свойства ссылок на garbage collection из указанного списка свойств доступа к файлу. Свойство ссылок на garbage collection устанавливается с помощью H5Pset_gc_references().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L54893):**

  ```lm2
  document\hdf5\hdf5\H5Pget_gc_references(input_fapl_id input_gc_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2451)

  Источник: [H5Ppublic.h:3776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3776) · [H5Ppublic.h:3797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3797)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_48e741a67295ff8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L54707)

  H5Pget_map_iterate() возвращает подсказки по итерации карты, `key_prefetch_size` и `key_alloc_size`, как установлено H5Pset_map_iterate_hints().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L54707):**

  ```lm2
  document\hdf5\hdf5\H5Pget_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pmapl.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=ru#line-182)

  Источник: [H5Ppublic.h:9260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9260) · [H5Ppublic.h:9278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ebba2436f9c4161).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52412)

  field structure #H5AC_cache_config_t показаны ниже: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52412):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_config(input_plist_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2369)

  Источник: [H5Ppublic.h:3829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3829) · [H5Ppublic.h:3866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f67dd3749cf6ea3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L52438)

  H5Pget_mdc_image_config() извлекает значения изображений cache метаданных в `config_ptr` для списка свойств доступа к файлу, указанного в \p plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L52438):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_image_config(input_plist_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2285)

  Источник: [H5Ppublic.h:3867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3867) · [H5Ppublic.h:3887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3887)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7ac5f3e548e60a28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L54408)

  cache метаданных — это центральная часть библиотеки HDF5, с помощью которой происходит чтение и запись всех метаданных файла. Метаданные файла обычно невидимы для пользователя и используются библиотекой для таких целей, как поиск и индексирование данных. Метаданные файла не следует путать с метаданными пользователя, которые состоят из атрибутов, созданных пользователями и прикрепленных к object HDF5, таким как dataset, с помощью вызовов H5A API .

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L54408):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_log_options(input_plist_id input_is_enabled input_location input_location_size input_start_on_access)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4670)

  Источник: [H5Ppublic.h:3888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3888) · [H5Ppublic.h:3931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L3931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7a4b4909785621e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53243)

  H5Pget_mpi_params() получает коммуникатор MPI и информацию, хранящуюся в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53243):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpi_params(input_fapl_id input_comm input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5290)

  Источник: [H5Ppublic.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5658) · [H5Ppublic.h:5673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_913b6d730899f946).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L54627)

  H5Pget_nprops() извлекает количество свойств в списке свойств или class списка свойств.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L54627):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nprops(input_id input_nprops)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-948)

  Источник: [H5Ppublic.h:1256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1256) · [H5Ppublic.h:1278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ac8eaa182438d72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L54369)

  H5Pget_obj_track_times() запрашивает список свойств создания object `plist_id`, чтобы определить, записывается ли время object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L54369):**

  ```lm2
  document\hdf5\hdf5\H5Pget_obj_track_times(input_plist_id input_track_times)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-418)

  Источник: [H5Ppublic.h:2222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2222) · [H5Ppublic.h:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8e38660327e8a10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L50536)

  H5Pget_size() получает размер значения свойства в byte. Эта function работает как со списками свойств, так и с class свойств.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L50536):**

  ```lm2
  document\hdf5\hdf5\H5Pget_size(input_id input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-747)

  Источник: [H5Ppublic.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1279) · [H5Ppublic.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ef8c4fc68de0889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55280)

  H5Pget_version() извлекает информацию о версии различных object для списка свойств создания файла. Любые parameter pointer, передаваемые как NULL, не запрашиваются.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55280):**

  ```lm2
  document\hdf5\hdf5\H5Pget_version(input_plist_id input_boot input_freelist input_stab input_shhdr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-442)

  Источник: [H5Ppublic.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10535) · [H5Ppublic.h:10562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10562)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec7825f4521bfa1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L50713)

  H5Pinsert1() создает новое свойство в списке свойств. Свойство будет существовать только в этом списке свойств и копиях, сделанных из него.

  **Результат:** \herr_t

  **Форма вызова [`H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L50713):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert1(input_plist_id input_name input_size input_value input_prp_set input_prp_get input_prp_delete input_prp_copy input_prp_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-395)

  Источник: [H5Pdeprec.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L255) · [H5Ppublic.h:10264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0c50e7c11ff669b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L50679)

  H5Pinsert2() создает новое свойство в списке свойств. Свойство будет существовать только в этом списке свойств и копиях, сделанных из него.

  **Результат:** \herr_t

  **Форма вызова [`H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L50679):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert2(input_plist_id input_name input_size input_value input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-585)

  Источник: [H5P.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L445) · [H5Ppublic.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1300)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a55eb56463967b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L42519)

  plist_id является member class списка свойств pclass_id.

  **Форма вызова [`H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L42519):**

  ```lm2
  document\hdf5\hdf5\H5Pisa_class(input_plist_id input_pclass_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1062)

  Источник: [H5P.c:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1038) · [H5Ppublic.h:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6b933bb69fb85e3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54138)

  H5Piterate() перебирает свойства object свойства, указанного в `id`, который может быть либо списком свойств, либо class свойств, по очереди выполняя указанную операцию над каждым свойством.

  **Результат:** В случае успеха: return value последнего вызова `iter_func`, если оно было ненулевым; ноль, если все свойства обработаны.
  При сбое отрицательное значение

  **Форма вызова [`H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54138):**

  ```lm2
  document\hdf5\hdf5\H5Piterate(input_id input_idx input_iter_func input_iter_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1175)

  Источник: [H5P.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1121) · [H5Ppublic.h:1570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c2cc27f121e395c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L50607)

  Прототипы function

  **Форма вызова [`H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L50607):**

  ```lm2
  document\hdf5\hdf5\H5Pregister1(input_cls_id input_name input_size input_def_value input_prp_create input_prp_set input_prp_get input_prp_del input_prp_copy input_prp_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdeprec.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-212)

  Источник: [H5Pdeprec.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdeprec.c#L72) · [H5Ppublic.h:10259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L10259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f521d758ef12f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L50645)

  H5Pregister2() регистрирует новое свойство в class списка свойств. Идентификатор `cls_id` можно получить, вызвав H5Pcreate_class(). Свойство будет существовать во всех object списка свойств `cl_id`, созданных после завершения этой процедуры. Имя свойства еще не должно существовать, иначе эта процедура завершится ошибкой. Необходимо указать значение свойства по умолчанию, и во всех новых списках свойств, созданных с использованием этого свойства, для свойства будет установлено значение по умолчанию. Для любой из процедур callback можно установить значение NULL, если они не нужны.

  **Результат:** \herr_t

  **Форма вызова [`H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L50645):**

  ```lm2
  document\hdf5\hdf5\H5Pregister2(input_cls_id input_name input_size input_def_value input_create input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-402)

  Источник: [H5P.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L247) · [H5Ppublic.h:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a855fb73e8b651c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L47480)

  H5Premove() удаляет свойство из списка свойств. Как свойства, которые существовали на момент создания списка свойств (т. е. свойства, зарегистрированные с помощью H5Pregister()), так и свойства, добавленные в список после его создания (т. е. добавленные с помощью H5Pinsert1(), могут быть удалены из списка свойств. Свойства не нужно удалять из списка свойств до закрытия самого списка; они будут освобождены автоматически при вызове H5Pclose().

  **Результат:** \herr_t

  **Форма вызова [`H5Premove`](../../docs/core_catalog/bindings/document.lm2#L47480):**

  ```lm2
  document\hdf5\hdf5\H5Premove(input_plist_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1295)

  Источник: [H5P.c:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1268) · [H5Ppublic.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1897)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c638a7bb91872e43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L49215)

  H5Pset() устанавливает новое значение свойства в списке свойств. Если для этого свойства зарегистрирована процедура callback `set`, `value` будет передана в эту процедуру, и любые изменения в `value` будут использоваться при установке значения свойства. Информация, на которую указывает pointer `value` (возможно, измененная callback `set`), копируется в значение списка свойств и может быть изменена приложением, выполняющим вызов H5Pset(), не затрагивая значение свойства.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset`](../../docs/core_catalog/bindings/document.lm2#L49215):**

  ```lm2
  document\hdf5\hdf5\H5Pset(input_plist_id input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-643)

  Источник: [H5P.c:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L611) · [H5Ppublic.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f4e2a8a24e54ba9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56275)

  H5Pset_dataset_io_hyperslab_selection() предназначен для использования вместе с #H5S_PLIST для файлового dataspace ID при вызове H5Dread() или H5Dwrite(). При использовании с #H5S_PLIST выбор, созданный одним или несколькими вызовами этой процедуры, используется для определения того, к каким элементам dataset необходимо получить доступ.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56275):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dataset_io_hyperslab_selection(input_plist_id input_rank input_op input_start input_stride input_count input_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdxpl.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2259)

  Источник: [H5Pdxpl.c:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdxpl.c#L2235) · [H5Ppublic.h:8535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L8535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1f3c06a85b8768a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52151)

  cache метаданных библиотеки довольно консервативен в отношении хранения метаданных object HDF5 (заголовки object, structure index фрагментов и т. д.), что может привести к увеличению размера cache, что приведет к нехватке memory в приложении или системе. Если свойство "evict on close" включено, оно приведет к удалению всех метаданных object из cache, если на метаданные не ссылается какой-либо другой открытый object.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52151):**

  ```lm2
  document\hdf5\hdf5\H5Pset_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4929)

  Источник: [H5Pfapl.c:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4913) · [H5Ppublic.h:4542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_54e2d287a91b835f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55949)

  H5Pset_gc_references() устанавливает flag ссылок на сбор мусора для файла.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55949):**

  ```lm2
  document\hdf5\hdf5\H5Pset_gc_references(input_fapl_id input_gc_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2421)

  Источник: [H5Pfapl.c:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2399) · [H5Ppublic.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L4907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c1a5c86437aa535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55696)

  H5Pset_map_iterate_hints() настраивает поведение H5Miterate() при предварительной выборке ключей для итерации. parameter `key_prefetch_size` указывает количество ключей для предварительной выборки за раз во время итерации. parameter `key_alloc_size` указывает начальный размер buffer, выделенного для хранения этих предварительно выбранных ключей. Если этот buffer слишком мал, он будет перераспределен в больший размер, хотя это может привести к дополнительному вводу-выводу.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55696):**

  ```lm2
  document\hdf5\hdf5\H5Pset_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pmapl.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=ru#line-151)

  Источник: [H5Pmapl.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pmapl.c#L133) · [H5Ppublic.h:9236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L9236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d7e9ec61045a2dda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52423)

  field structure #H5AC_cache_config_t показаны ниже: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52423):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_config(input_plist_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2326)

  Источник: [H5Pfapl.c:2315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2315) · [H5Ppublic.h:5148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e4de44b047b2c53c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L52448)

  H5Pset_mdc_image_config() устанавливает параметр изображения cache метаданных со значениями конфигурации, указанными `config_ptr`, для списка свойств доступа к файлам, указанного в `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L52448):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_image_config(input_plist_id input_config_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2242)

  Источник: [H5Pfapl.c:2231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L2231) · [H5Ppublic.h:5694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ec7d8faea5c1417).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L52311)

  cache метаданных — это центральная часть библиотеки HDF5, с помощью которой происходит чтение и запись всех метаданных файла. Метаданные файла обычно невидимы для пользователя и используются библиотекой для таких целей, как поиск и индексирование данных. Метаданные файла не следует путать с метаданными пользователя, которые состоят из атрибутов, созданных пользователями и прикрепленных к object HDF5, таким как dataset, с помощью вызовов H5A API .

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L52311):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_log_options(input_plist_id input_is_enabled input_location input_start_on_access)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4626)

  Источник: [H5Pfapl.c:4616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L4616) · [H5Ppublic.h:5178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c40b6c7b08087df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L47182)

  H5Pset_mpi_params() устанавливает коммуникатор MPI и информацию, хранящуюся в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L47182):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mpi_params(input_fapl_id input_comm input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pfapl.c:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5325)

  Источник: [H5Pfapl.c:5315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pfapl.c#L5315) · [H5Ppublic.h:5675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L5675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f25e5294fc33ae8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L42607)

  Подпрограмма 1.8.8 Fortran, представленная в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L42607):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nbit(input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pdcpl.c:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2982)

  Источник: [H5Pdcpl.c:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pdcpl.c#L2972) · [H5Ppublic.h:6810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L6810)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_670a4e9e9dbdf158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L52289)

  H5Pset_obj_track_times() устанавливает свойство в списке свойств создания object `plist_id`, которое управляет записью времени, связанного с object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L52289):**

  ```lm2
  document\hdf5\hdf5\H5Pset_obj_track_times(input_plist_id input_track_times)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Pocpl.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-378)

  Источник: [H5Pocpl.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Pocpl.c#L354) · [H5Ppublic.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L2805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b98e2440f807418d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L47449)

  H5Punregister() удаляет свойство из class списка свойств. Будущие списки свойств, созданные на основе этого class, не будут содержать это свойство; существующие списки свойств, содержащие это свойство, не затрагиваются.

  **Результат:** \herr_t

  **Форма вызова [`H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L47449):**

  ```lm2
  document\hdf5\hdf5\H5Punregister(input_pclass_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5P.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1414)

  Источник: [H5P.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5P.c#L1390) · [H5Ppublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ppublic.h#L1955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_211a53ecf2b6fa72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
