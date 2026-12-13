# Параметры доступа и хранения

Параметры доступа и хранения — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L40337) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L56215)

  ---------------------------------------------------------- Функция H5PTappend() записывает packet `nrecords` в конец таблицы packet, указанной `table_id.` `data` , и представляет собой buffer, содержащий данные для записи. Для таблицы packet, содержащей packet фиксированной длины, эти данные должны относиться к datatype таблицы packet. Для таблицы packet переменной длины данные должны быть в форме структур #hvl_t.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTappend`](../../docs/core_catalog/bindings/document.lm2#L56215):**

  ```lm2
  document\hdf5\hdf5\H5PTappend(input_table_id input_nrecords input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTappend

  Цель: Добавляет packet в конец таблицы packet.

  </details>

  **Реализация C:** [H5PT.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-462)

  Источник: [H5PT.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-453) · [H5PTpublic.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:56200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_835dbd6858c147e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L43976)

  -------------------------------------------------------------------------- H5PTclose() завершает доступ к таблице packet, указанной `table_id.`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTclose`](../../docs/core_catalog/bindings/document.lm2#L43976):**

  ```lm2
  document\hdf5\hdf5\H5PTclose(input_table_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTclose

  Цель: закрывает таблицу (т. е. очищает все открытые ресурсы, используемые таблицей).

  </details>

  **Реализация C:** [H5PT.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-418)

  Источник: [H5PT.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-408) · [H5PTpublic.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29d5ba0ef8a4076f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L50574)

  ------------------------------------------------------------------------- H5PTcreate() создает и открывает таблицу packet с именем dset_name, прикрепленную к object, указанному идентификатором `loc_id.`. Созданная таблица packet в конечном итоге должна быть закрыта с помощью H5PTclose().

  **Результат:** Возвращает идентификатор новой таблицы packet или
  #H5I_INVALID_HID при ошибке.

  Успех: таблица ID, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate`](../../docs/core_catalog/bindings/document.lm2#L50574):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate(input_loc_id input_dset_name input_dtype_id input_chunk_size input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype `dtype_id` может указывать любой datatype, включая данные переменной длины.  Если `dtype_id` указывает составной datatype, одно или несколько field в этом составном type могут иметь переменную длину.

  chunk_size — это размер количества записей таблицы на фрагмент.
  dataset таблицы packet используют фрагментированное storage HDF5, что позволяет им расти. Это значение позволяет пользователю установить размер чанка. Размер чанка влияет на производительность.

  -------------------------------------------------------------------------
  function: H5PTcreate

  Цель: Создает dataset, содержащий таблицу, и возвращает идентификатор таблицы. (В основном скопировано из H5PTcreate_fl)

  Эта function в настоящее время не обрабатывает данные заполнения.  Заполнять данные не требуется, поскольку изначально таблица имеет размер 0.

  с: 1.10.0  и 1.8.17

  </details>

  **Реализация C:** [H5PT.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-56)

  Источник: [H5PT.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-42) · [H5PTpublic.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-122) · [Адаптер LMX: document.lm2:50555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50555)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ceb8cce54449c46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L50595)

  Эту function можно удалить из таблицы packet в версии 1.8.19..

  **Результат:** Успех: таблица ID, Ошибка: отрицательный результат.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate_fl`](../../docs/core_catalog/bindings/document.lm2#L50595):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_fl(input_loc_id input_dset_name input_dtype_id input_chunk_size input_compression)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTcreate_fl

  Цель: Создает dataset, содержащий таблицу, и возвращает идентификатор таблицы.

  Эта function в настоящее время не обрабатывает данные заполнения.  Заполнять данные не требуется, поскольку изначально таблица имеет размер 0.

  </details>

  **Реализация C:** [H5PT.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-169)

  Источник: [H5PT.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-153) · [H5PTpublic.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:50579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50579)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e512d6430de51e7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L43987)

  ------------------------------------------------------------------------- В каждой таблице packet хранится index packet "current", чтобы `get_next` мог перебирать packet по порядку. H5PTcreate_index() инициализирует index таблицы packet и должен вызываться перед использованием `get_next.`. index должен инициализироваться каждый раз, когда создается или открывается таблица packet; эта информация теряется при закрытии таблицы packet.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTcreate_index`](../../docs/core_catalog/bindings/document.lm2#L43987):**

  ```lm2
  document\hdf5\hdf5\H5PTcreate_index(input_table_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTcreate_index, H5PTset_index, H5PTget_index

  Назначение: Сбрасывает, устанавливает и получает текущий index record для таблицы packet.

  </details>

  **Реализация C:** [H5PT.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-616)

  Источник: [H5PT.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-607) · [H5PTpublic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-445) · [Адаптер LMX: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb2287b39ef6be12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L56251)

  ---------------------------------------------------------- При чтении packet переменной длины для их хранения автоматически выделяется memory, которую необходимо освободить. H5PTfree_vlen_buff() освобождает эту memory, и ее следует вызывать всякий раз, когда packet считываются из таблицы packet переменной длины.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL
  -2 , если memory была освобождена, но произошла другая ошибка.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTfree_vlen_buff`](../../docs/core_catalog/bindings/document.lm2#L56251):**

  ```lm2
  document\hdf5\hdf5\H5PTfree_vlen_buff(input_table_id input_bufflen input_buff)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.10.0  и 1.8.17 function вновь представлена.
  function была удалена в 1.8.3.

  -------------------------------------------------------------------------
  . function: H5PTfree_vlen_buff.

  Цель: Освобождает memory, используемую при чтении таблицы packet переменной длины.

  </details>

  **Реализация C:** [H5PT.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-752)

  Источник: [H5PT.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-740) · [H5PTpublic.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:56237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56237)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a118c06844c68da0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L44020)

  ------------------------------------------------------------------------- H5PTget_dataset() возвращает идентификатор dataset, хранящего таблицу packet `table_id.`. Этот идентификатор dataset будет закрыт с помощью H5PTclose().

  **Результат:** Возвращает идентификатор dataset или H5I_INVALID_HID в случае ошибки.

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_dataset`](../../docs/core_catalog/bindings/document.lm2#L44020):**

  ```lm2
  document\hdf5\hdf5\H5PTget_dataset(input_table_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTget_dataset

  Цель: Возвращает внутренний dataset этой таблицы packet.

  с: 1.10.0  и 1.8.17

  </details>

  **Реализация C:** [H5PT.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-799)

  Источник: [H5PT.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-790) · [H5PTpublic.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44010)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_060ecd13586b5ad6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54765)

  ------------------------------------------------------------------------- Функция H5PTget_index() возвращает index текущей record pt_index для таблицы, идентифицированной `table_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5PTget_index`](../../docs/core_catalog/bindings/document.lm2#L54765):**

  ```lm2
  document\hdf5\hdf5\H5PTget_index(input_table_id input_pt_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.8.0

  </details>

  **Реализация C:** [H5PT.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-640)

  Источник: [H5PTpublic.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:54755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54755) · [H5PTpublic.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:54755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_39ffe14d22c7fb1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L56270)

  ------------------------------------------------------------------------- H5PTget_next() считывает packet `nrecords`, начиная с "current index", из таблицы packet, указанной `table_id.`. index таблицы packet устанавливается и сбрасывается с помощью H5PTset_index(), а H5PTcreate_index(). `data`  представляет собой buffer, в который должны помещаться данные. читать.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_next`](../../docs/core_catalog/bindings/document.lm2#L56270):**

  ```lm2
  document\hdf5\hdf5\H5PTget_next(input_table_id input_nrecords input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для таблицы packet, содержащей record переменной длины, данные, возвращаемые в buffer, будут иметь форму структуры #hvl_t, содержащей длину данных и pointer на нее в memory.
  memory, используемая этими данными, должна быть освобождена с помощью H5PTfree_vlen_buff().

  -------------------------------------------------------------------------
  function: H5PTget_next

  Цель: считывает packet, начиная с текущего index, и обновляет этот index.

  </details>

  **Реализация C:** [H5PT.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-502)

  Источник: [H5PT.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-492) · [H5PTpublic.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:56255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0eb804ddb6982b62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54751)

  ------------------------------------------------------------------------- Функция H5PTget_num_packets() возвращает по ссылке количество packet в таблице packet, указанной `table_id.`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_num_packets`](../../docs/core_catalog/bindings/document.lm2#L54751):**

  ```lm2
  document\hdf5\hdf5\H5PTget_num_packets(input_table_id input_nrecords)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTget_num_packets

  Назначение: Возвращает по ссылке количество packet в таблице packet.

  </details>

  **Реализация C:** [H5PT.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-667)

  Источник: [H5PT.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-658) · [H5PTpublic.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:54740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54740)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e5fbf7fddd529f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L44030)

  ------------------------------------------------------------------------- H5PTget_type() возвращает идентификатор datatype, используемый таблицей packet `table_id.`. Этот идентификатор datatype будет закрыт с помощью H5PTclose().

  **Результат:** Возвращает идентификатор datatype или H5I_INVALID_HID в случае ошибки.

  Успех: datatype ID, Ошибка: H5I_INVALID_HID.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTget_type`](../../docs/core_catalog/bindings/document.lm2#L44030):**

  ```lm2
  document\hdf5\hdf5\H5PTget_type(input_table_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTget_type

  Цель: Возвращает type серверной части этой таблицы packet.

  с: 1.10.0  и 1.8.17

  </details>

  **Реализация C:** [H5PT.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-824)

  Источник: [H5PT.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-815) · [H5PTpublic.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44010)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fd72b182cd3371e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L43996)

  -------------------------------------------------------------------------- H5PTis_valid() возвращает неотрицательное значение, если table_id соответствует открытой таблице packet, и возвращает отрицательное значение в противном случае.

  **Результат:** Возвращает неотрицательное значение, если `table_id` является допустимой таблицей packet, в противном случае возвращает отрицательное значение.

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTis_valid`](../../docs/core_catalog/bindings/document.lm2#L43996):**

  ```lm2
  document\hdf5\hdf5\H5PTis_valid(input_table_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTis_valid

  Цель: проверяет идентификатор таблицы.

  </details>

  **Реализация C:** [H5PT.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-693)

  Источник: [H5PT.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-684) · [H5PTpublic.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_749dae7362c62e9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L44006)

  ---------------------------------------------------------- Функция H5PTis_varlen() возвращает 1 (TRUE) , если `table_id` представляет собой таблицу packet, содержащую record переменной длины. Он возвращает 0 (FALSE) , если `table_id` представляет собой таблицу packet, содержащую record фиксированной длины. Если `table_id` не является таблицей packet, возвращается отрицательное значение.

  **Результат:** Возвращает 1 для таблицы packet переменной длины, 0 для таблицы фиксированной длины или отрицательное значение в случае ошибки.

  Верно: 1, Ложь: 0, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTis_varlen`](../../docs/core_catalog/bindings/document.lm2#L44006):**

  ```lm2
  document\hdf5\hdf5\H5PTis_varlen(input_table_id)
  ```

  <a id="worked-capi_83aabe3eacfc255a"></a>
  **Пример на LMX · `H5PTis_varlen`**

  Проверим ответ HDF5 после `H5PTis_varlen`.

  ```lm2
  document\hdf5\hdf5\H5HL_DLL_herr_t: status := document\hdf5\hdf5\H5PTis_varlen(table_id)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.10.0  и 1.8.17 function вновь представлена.
  function была удалена в 1.8.3.

  -------------------------------------------------------------------------
  . function: H5PTis_varlen.

  Назначение: Возвращает 1, если table_id соответствует таблице packet с record переменной длины, или 0 для record фиксированной длины.

  </details>

  **Реализация C:** [H5PT.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-712)

  Источник: [H5PT.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-702) · [H5PTpublic.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83aabe3eacfc255a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L48173)

  -------------------------------------------------------------------------- H5PTopen() открывает существующую таблицу packet в файле или группе, указанной `loc_id.` `dset_name`  — это имя таблицы packet и используется для ее идентификации в файле. Эта function используется для открытия как таблиц packet фиксированной длины, так и таблиц packet переменной длины. Таблица packet позже должна быть закрыта с помощью H5PTclose().

  **Результат:** Возвращает идентификатор таблицы packet или
  #H5I_INVALID_HID при ошибке.

  Успех: таблица ID, Ошибка: отрицательный результат.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTopen`](../../docs/core_catalog/bindings/document.lm2#L48173):**

  ```lm2
  document\hdf5\hdf5\H5PTopen(input_loc_id input_dset_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PTopen

  Цель: открывает dataset, содержащий таблицу, и возвращает идентификатор таблицы.

  </details>

  **Реализация C:** [H5PT.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-271)

  Источник: [H5PT.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-261) · [H5PTpublic.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:48160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1013a9cb79f72a0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L52729)

  ------------------------------------------------------------------------- Функция H5PTread_packets() считывает packet `nrecords`, начиная с номера packet `start`, из таблицы packet, указанной table_id. `data` , — это buffer, в который должны считываться данные.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.
  -------------------------------------------------------------------------

  **Форма вызова [`H5PTread_packets`](../../docs/core_catalog/bindings/document.lm2#L52729):**

  ```lm2
  document\hdf5\hdf5\H5PTread_packets(input_table_id input_start input_nrecords input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для таблицы packet, содержащей record переменной длины, данные, возвращаемые в buffer, будут иметь форму структур #hvl_t, каждая из которых содержит длину данных и pointer на нее в memory. memory, используемая этими данными, должна быть освобождена с помощью H5PTfree_vlen_buff().

  -------------------------------------------------------------------------
  function: H5PTread_packets

  Назначение: Считывает packet из любого места таблицы packet.

  </details>

  **Реализация C:** [H5PT.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-535)

  Источник: [H5PT.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-526) · [H5PTpublic.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-302) · [Адаптер LMX: document.lm2:52713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f8ca267378ebcfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L52529)

  ------------------------------------------------------------------------- В каждой таблице packet хранится index packet "current", чтобы `get_next` мог перебирать packet по порядку. H5PTset_index() устанавливает этот index так, чтобы он указывал на указанный пользователем packet (packet имеют нулевой index).

  **Результат:** \herr_t

  **Форма вызова [`H5PTset_index`](../../docs/core_catalog/bindings/document.lm2#L52529):**

  ```lm2
  document\hdf5\hdf5\H5PTset_index(input_table_id input_pt_index)
  ```

  **Реализация C:** [H5PT.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PT.c&lang=ru#line-628)

  Источник: [H5PTpublic.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52518) · [H5PTpublic.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5PTpublic.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d01a1fad9312396a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Выбор драйвера и параллельный доступ

| Аргументы | Назначение и использование |
| --- | --- |
| `fapl_id`, `plist_id`, `dxpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `fa`, `fa_out`, `block_size`, `comm`, `info`, `xfer_mode`, `driver_config`, `config_ptr` | MPI-коммуникатор/Info, режим I/O и настройки файлового драйвера. Get-варианты возвращают настройку через соответствующий результат, set-варианты получают её. |

- [`document\hdf5\H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L43563)

  {doc} таблицы/fileDriverLists.dox supported_file_driver_table </div>

  **Результат:** Успех: низкоуровневый драйвер ID, который является тем же самым ID, который использовался, когда драйвер был установлен для списка свойств. Драйвер ID действителен только до тех пор, пока файл драйвера остается зарегистрированным.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver`](../../docs/core_catalog/bindings/document.lm2#L43563):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В этот список не включены пользовательские драйверы, которые могут быть определены и зарегистрированы пользователем.

  Возвращенный идентификатор драйвера действителен только до тех пор, пока файловый драйвер остается зарегистрированным.

  -------------------------------------------------------------------------
  function: H5Pget_driver

  Цель: вернуть ID низкоуровневого файлового драйвера.  PLIST_ID должен быть списком свойств доступа к файлам.

  Примечание. Возвращенный ID не следует закрывать.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Pfapl.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1462)

  Источник: [H5Pfapl.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1444) · [H5Ppublic.h:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3486) · [Адаптер LMX: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43539)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_13872409af45d138).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L54204)

  H5Pget_driver_config_str() извлекает строковое представление конфигурации для драйвера, установленного в данном FAPL. Возвращенную string можно использовать для настройки того же драйвера аналогичным образом.

  **Результат:** В случае успеха возвращает длину string конфигурации драйвера (не включая терминатор NUL). Возвращает отрицательный результат в случае неудачи.

  Длина string конфигурации драйвера в случае успеха (не включая терминатор NUL). Отрицательное значение в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver_config_str`](../../docs/core_catalog/bindings/document.lm2#L54204):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_config_str(input_fapl_id input_config_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `config_buf` равен NULL, просто возвращается длина string конфигурации драйвера. Затем вызывающая сторона может выделить buffer соответствующего размера и снова вызвать эту процедуру.

  -------------------------------------------------------------------------
  function: H5Pget_driver_config_str

  Цель: Получает строковое представление конфигурации для драйвера, установленного на данном FAPL. Возвращенную string можно использовать для настройки того же драйвера аналогичным образом.

  `config_buf` может быть NULL, и в этом случае просто возвращается длина string конфигурации драйвера. Затем вызывающая сторона может выделить buffer соответствующего размера и снова вызвать эту процедуру.

  с: 1.14.0

  </details>

  **Реализация C:** [H5Pfapl.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1620)

  Источник: [H5Pfapl.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1601) · [H5Ppublic.h:3556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3556) · [Адаптер LMX: document.lm2:54190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54190)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be7378db9d6e36d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L43616)

  H5Pget_driver_info() возвращает pointer на информацию, специфичную для драйвера файла, для драйвера низкого уровня, связанного со списком свойств доступа к файлу или передачи данных `plist_id.`

  **Результат:** Возвращает pointer на structure, содержащую низкоуровневую информацию о драйвере. В противном случае возвращается NULL. NULL , который также возвращается, если не было зарегистрировано никаких свойств, специфичных для драйвера. В этом случае в stack не помещается никакая ошибка.

  Успех: Ptr для *некопированной* structure данных драйвера, если таковая имеется.

  Ошибка: NULL. Null также возвращается, если драйвер не зарегистрировал никаких свойств, специфичных для драйвера, хотя в этом случае в stack не помещается никакая ошибка.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_driver_info`](../../docs/core_catalog/bindings/document.lm2#L43616):**

  ```lm2
  document\hdf5\hdf5\H5Pget_driver_info(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer, возвращаемый этой function, указывает на «нескопированную» структуру. Версии этой структуры, специфичные для драйвера, определяются для каждого низкоуровневого драйвера в соответствующем файле исходного кода H5FD*.c. Например, для драйвера MULTI используется структура H5FD_multi_fapl_t, определенная в H5FDmulti.c.

  Если свойства, специфичные для драйвера, не были зарегистрированы, H5Pget_driver_info() возвращает NULL.

  1.10.1 Return, значение которого было изменено с \em void * на const \em void *.
  1.8.2 Function, опубликованная в этом выпуске; в предыдущих выпусках эта function описывалась только в документации драйвера виртуального файла.

  -------------------------------------------------------------------------
  function: H5Pget_driver_info

  Назначение: Возвращает pointer непосредственно на информацию о доступе к файлу, специфичную для драйвера файла.

  примечание: H5Pget_driver_info() и H5Pset_driver() используются только при создании драйвера виртуального файла (VFD) на уровне виртуального файла (VFL).

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1534)

  Источник: [H5Pfapl.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1517) · [H5Ppublic.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3516) · [Адаптер LMX: document.lm2:43604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04274cdf114a8d82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53538)

  H5Pget_dxpl_mpio() запрашивает режим передачи данных, установленный в данный момент в списке свойств передачи данных `dxpl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53538):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По возвращении `xfer_mode` содержит режим передачи данных, если он не равен нулю.

  H5Pget_dxpl_mpio() не является коллективной function.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmpio.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-584)

  Источник: [H5FDmpio.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:53529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53529) · [H5FDmpio.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:53529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_334a063f44fa0b03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43260)

  ------------------------------------------------------------------------- function: H5Pget_elink_fapl

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43260):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_fapl(input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Получает идентификатор списка свойств доступа к файлу, установленный для свойства доступа по ссылке.

  </details>

  **Реализация C:** [H5Plapl.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1033)

  Источник: [H5Plapl.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1022) · [H5Ppublic.h:9437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9437) · [Адаптер LMX: document.lm2:43252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_921d74ea0f5bc193).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55408)

  H5Pget_fapl_core() запрашивает свойства драйвера #H5FD_CORE, установленные H5Pset_fapl_core().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L55408):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDcore.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-620)

  Источник: [H5FDcore.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:55396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55396) · [H5FDcore.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=ru#line-100) · [Адаптер LMX: document.lm2:55396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55396)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aa2c1d25dc8b274a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55500)

  H5Pget_fapl_direct() извлекает необходимое memory alignment (alignment \p), размер блока файловой системы (`block_size`) и размер buffer копирования (`cbuf_size`) для драйвера прямого ввода-вывода #H5FD_DIRECT из списка свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L55500):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_direct(input_fapl_id input_boundary input_block_size input_cbuf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. H5Pset_fapl_direct() для обсуждения этих значений, требований и важных соображений.

  с: 1.8.0

  </details>

  **Реализация C:** [H5FDdirect.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=ru#line-252)

  Источник: [H5FDdirect.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:55487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55487) · [H5FDdirect.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:55487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_55fe0032cc343e6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54824)

  H5Pget_fapl_family() возвращает список свойств доступа к файлу для использования с семейным драйвером. Эта информация возвращается через выходные parameter.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L54824):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDfamily.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=ru#line-373)

  Источник: [H5FDfamily.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:54812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54812) · [H5FDfamily.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:54812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54812)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49ecb019a4f817c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53413)

  H5Pget_fapl_hdfs() запрашивает свойства драйвера #H5FD_HDFS, установленные H5Pset_fapl_hdfs().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53413):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_hdfs(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.6

  </details>

  **Реализация C:** [H5FDhdfs.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=ru#line-610)

  Источник: [H5FDhdfs.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:53404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53404) · [H5FDhdfs.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:53404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53404)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33ea4a0b9e1bc21e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53444)

  H5Pget_fapl_ioc() запрашивает указанный список свойств доступа к файлам для свойств драйвера #H5FD_IOC, установленных H5Pset_fapl_ioc(). Если драйвер #H5FD_IOC не установлен в списке свойств доступа к файлам, возвращается конфигурация по умолчанию. Приложение HDF5 может использовать эту функцию для ручной настройки драйвера #H5FD_IOC, вызывая H5Pget_fapl_ioc() для вновь созданного списка свойств доступа к файлам, корректируя значения по умолчанию, а затем вызывая H5Pset_fapl_ioc() с настроенной structure H5FD_ioc_config_t.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53444):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ioc(input_fapl_id input_config_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pget_fapl_ioc

  Назначение: Возвращает информацию о списке свойств доступа к файлу IOC через structure config_out.

  Ошибка, если config_out получен без заранее установленной действительной магической информации и информации о версии.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDioc.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-360)

  Источник: [H5FDioc.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-347) · [H5FDioc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:53431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2681fd6bd430bea9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53511)

  H5Pget_fapl_mirror() запрашивает свойства драйвера #H5FD_MIRROR, установленные H5Pset_fapl_mirror().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53511):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mirror(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.7

  </details>

  **Реализация C:** [H5FDmirror.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=ru#line-1237)

  Источник: [H5FDmirror.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:53502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53502) · [H5FDmirror.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:53502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cc155812d86e124c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53962)

  Если в списке свойств доступа к файлу установлен драйвер #H5FD_MPIO, H5Pget_fapl_mpio() возвращает дубликаты сохраненного коммуникатора MPI и object Info через pointer `comm` и `info`, если эти значения не равны нулю.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L53962):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поскольку коммуникатор MPI и object Info являются дубликатами хранимой информации, будущие изменения в списке свойств доступа не повлияют на них. Приложение несет ответственность за освобождение этих object.

  1.4.5 Обработка object MPI Communicator и Info изменена в этом выпуске. Дубликат каждого из них теперь хранится в списке свойств вместо pointer на каждый из них.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmpio.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-474)

  Источник: [H5FDmpio.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53950) · [H5FDmpio.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c36402371872c76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53497)

  H5Pget_fapl_multi() возвращает информацию о списке свойств доступа к нескольким файлам.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L53497):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmulti.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-326)

  Источник: [H5FDmulti.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:53479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53479) · [H5FDmulti.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:53479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d240c1fee2ae0d17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53554)

  ---------------------------------------------------------- H5Pget_fapl_onion() извлекает structure H5FD_onion_fapl_info_t из списка свойств доступа к файлу, установленного для лукового драйвера VFD.

  **Результат:** \herr_t

  Успех: неотрицательное значение (SUCCEED).
  Сбой: отрицательное значение (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L53554):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_onion(input_fapl_id input_fa_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -----------------------------------------------------------------------------
  function: H5Pget_fapl_onion

  Цель: Скопировать информацию о конфигурации Onion из FAPL в `fapl_id` в pointer назначения `fa_out`.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDonion.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-271)

  Источник: [H5FDonion.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-260) · [H5FDonion.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:53543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53543)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a2fed2090cb8f5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53567)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L53567):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3(input_fapl_id input_fa_out)
  ```

  **Реализация C:** [H5FDros3.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-499)

  Источник: [H5FDros3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:53559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53559) · [H5FDros3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:53559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f307b3f5aae1e81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55482)

  ------------------------------------------------------------------------- function: H5Pget_fapl_ros3_block_caching

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L55482):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает любые parameter кэширования блоков ввода-вывода, установленные для ros3 VFD.

  с: 2.2.0

  </details>

  **Реализация C:** [H5FDros3.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1119)

  Источник: [H5FDros3.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1109) · [H5FDros3.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:55462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee441543f190061c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L56322)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L56322):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_endpoint(input_fapl_id input_size input_endpoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 2.0.0

  </details>

  **Реализация C:** [H5FDros3.c:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-987)

  Источник: [H5FDros3.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56312) · [H5FDros3.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:56312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_092187cd51eebefc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L56336)

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L56336):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_ros3_token(input_fapl_id input_size input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.2

  </details>

  **Реализация C:** [H5FDros3.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-626)

  Источник: [H5FDros3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56326) · [H5FDros3.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:56326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56326)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f84ef2d6bb41b24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53581)

  H5Pset_fapl_splitter() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера разделителя.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53581):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разделитель VFD повторяет манипуляции с файлами (например, создание, усечение) и вызовы записи во второй файл.

  Примечание. Разделитель VFD не следует путать с разделителем VFD, который является упрощением мульти-VFD и создает отдельные файлы для метаданных и данных.

  с: 1.12.1,  обратно портирован на 1.10.7

  </details>

  **Реализация C:** [H5FDsplitter.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=ru#line-306)

  Источник: [H5FDsplitter.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53572) · [H5FDsplitter.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce2d07a07bb2b73c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53607)

  H5Pget_fapl_subfiling() запрашивает указанный список свойств доступа к файлам для свойств драйвера #H5FD_SUBFILING, установленных H5Pset_fapl_subfiling(). Если драйвер #H5FD_SUBFILING не установлен в списке свойств доступа к файлам, возвращается конфигурация по умолчанию. Приложение HDF5 может использовать эту функцию для ручной настройки драйвера #H5FD_SUBFILING, вызывая H5Pget_fapl_subfiling() для вновь созданного списка свойств доступа к файлам, корректируя значения по умолчанию, а затем вызывая H5Pset_fapl_subfiling() с настроенной structure H5FD_subfiling_config_t.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L53607):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fapl_subfiling(input_fapl_id input_config_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field `ioc_fapl_id` возвращаемой structure будет ID скопированного или вновь созданного списка свойств, который следует закрыть с помощью H5Pclose(), когда structure конфигурации больше не используется. Приложение также должно сначала закрыть этот список свойств ID, если field `ioc_fapl_id` будет назначен другой список свойств ID.

  -------------------------------------------------------------------------
  function: H5Pget_fapl_subfiling

  Назначение: Возвращает информацию о списке свойств доступа к файлу подфайла через argument function.

  Примечание. H5Pget_fapl_subfiling() возвращает свойства драйвера #H5FD_SUBFILING в том виде, в каком они были изначально установлены для списка свойств доступа к файлам с помощью H5Pset_fapl_subfiling().
  Альтернативно, свойства драйвера можно изменить во время выполнения в соответствии со значениями, установленными для #H5FD_SUBFILING_STRIPE_SIZE, #H5FD_SUBFILING_IOC_PER_NODE и
  #H5FD_SUBFILING_IOC_SELECTION_CRITERIA Переменные среды. Однако свойства драйвера, заданные через переменные среды, не будут отражены в том, что возвращается функцией H5Pget_fapl_subfiling(), поэтому приложению может потребоваться проверить эти переменные среды, чтобы получить точные значения свойств драйвера #H5FD_SUBFILING.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDsubfiling.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-524)

  Источник: [H5FDsubfiling.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-513) · [H5FDsubfiling.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:53594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6123c3f1c12b3cd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L53270)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5Pset_dxpl_mpio(). Однако HDF5 иногда игнорирует этот запрос и вместо этого выполняет независимый ввод-вывод. Это свойство позволяет пользователю увидеть, какой тип ввода-вывода HDF5 фактически выполнялся. Используемое совместно с H5Pget_mpio_actual_io_mode(), это свойство позволяет пользователю точно определить, что сделал HDF5 при попытке коллективного ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_actual_chunk_opt_mode`](../../docs/core_catalog/bindings/document.lm2#L53270):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_chunk_opt_mode(input_plist_id input_actual_chunk_opt_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_mpio_actual_chunk_opt_mode() извлекает type оптимизации фрагмента, выполненной при запросе коллективного ввода-вывода. Это свойство устанавливается до того, как произойдет ввод-вывод, и будет установлено, даже если ввод-вывод завершится неудачно.

  Допустимые значения, возвращаемые в `actual_chunk_opt_mode`:
  это H5D_mpio_actual_chunk_opt_mode_t_snip \click4more

  с: 1.8.8

  </details>

  **Реализация C:** [H5Pdxpl.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1899)

  Источник: [H5Ppublic.h:8403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8403) · [Адаптер LMX: document.lm2:53257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53257) · [H5Ppublic.h:8434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8434) · [Адаптер LMX: document.lm2:53257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53257)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e8d5eb7e81fa1363).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L53287)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5Pset_dxpl_mpio(). Однако HDF5 иногда игнорирует этот запрос и вместо этого выполняет независимый ввод-вывод. Это свойство позволяет пользователю увидеть, какой тип ввода-вывода HDF5 фактически выполнялся. Используемое в сочетании с H5Pget_mpio_actual_chunk_opt_mode(), это свойство позволяет пользователю точно определить, что HDF5 сделал при попытке коллективного ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_actual_io_mode`](../../docs/core_catalog/bindings/document.lm2#L53287):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_actual_io_mode(input_plist_id input_actual_io_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_mpio_actual_io_mode() извлекает type ввода-вывода, выполненного при выборе текущего процесса. Это свойство устанавливается после завершения всех операций ввода-вывода; в случае сбоя ввода-вывода он не будет установлен.

  Допустимые значения, возвращаемые в `actual_io_mode`:
  это H5D_mpio_actual_io_mode_t_snip \click4more

  внимание: все процессы не обязательно должны иметь одинаковое значение. Например, если ввод-вывод выполняется с использованием схемы многоблочной оптимизации, выбор одного процесса может включать только фрагменты, доступ к которым осуществляется коллективно, тогда как другой может включать фрагменты, доступ к которым осуществляется независимо. В этом случае первый процесс сообщит
  #H5D_MPIO_CHUNK_COLLECTIVE пока второй сообщит
  #H5D_MPIO_CHUNK_INDEPENDENT.

  см.: H5Pget_mpio_no_collective_cause(), H5Pget_mpio_actual_chunk_opt_mode()

  начиная с: 1.8.8

  </details>

  **Реализация C:** [H5Pdxpl.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1931)

  Источник: [H5Ppublic.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8436) · [Адаптер LMX: document.lm2:53275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53275) · [H5Ppublic.h:8476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8476) · [Адаптер LMX: document.lm2:53275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e2ed63431920940).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55806)

  Мотивация: пользователь может запросить коллективный ввод-вывод через список свойств передачи данных (DXPL), который был соответствующим образом изменен с помощью H5P_SET_DXPL_MPIO. Однако существуют условия, при которых HDF5 может отказаться от коллективного ввода-вывода и выполнить независимый ввод-вывод. Такие причины могут быть разными в разных процессах параллельного приложения. Эта function позволяет пользователю определить, что заставило библиотеку HDF5 пропускать коллективный ввод-вывод локально, то есть в локальном процессе, и глобально, во всех процессах.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpio_no_collective_cause`](../../docs/core_catalog/bindings/document.lm2#L55806):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpio_no_collective_cause(input_plist_id input_local_no_collective_cause input_global_no_collective_cause)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_mpio_no_collective_cause() служит двум целям. Его можно использовать, чтобы определить, использовался ли коллективный ввод-вывод для последнего предыдущего вызова параллельного ввода-вывода. Если коллективный ввод-вывод не использовался, function извлекает локальные и глобальные причины, которые привели к сбою коллективного ввода-вывода в этом параллельном вызове ввода-вывода. Свойства, полученные этой function, устанавливаются до выполнения ввода-вывода и сохраняются даже в случае сбоя ввода-вывода.

  Допустимые значения, возвращаемые в `local_no_collective_cause` и \p global_no_collective_cause, следующие или, если существует несколько причин, побитовое OR соответствующих причин; числа в центральном столбце — это значения bitmask:
  это H5D_mpio_no_collective_cause_t_snip \click4more

  Внимание: каждый процесс определяет, может ли он выполнять коллективный ввод-вывод, и передает результат. Эти результаты объединяются для принятия коллективного решения; коллективный ввод-вывод будет выполняться только в том случае, если все процессы могут выполнять коллективный ввод-вывод.\n Если коллективный ввод-вывод не использовался, причины, которые препятствовали этому, сообщаются отдельным процессом посредством перечисляемого набора. Причины могут различаться в зависимости от процесса, поэтому H5Pget_mpio_no_collective_cause() возвращает два значения свойства.

  Первое значение — это значение, создаваемое локальным процессом для сообщения о локальных причинах. Эта локальная информация кодируется в перечислении `H5D_mpio_no_collective_cause_t`, описанном выше, при этом все отдельные причины объединяются в одно значение перечисления посредством побитовой операции OR. Второе значение сообщает о глобальных причинах; это глобальное значение является результатом побитовой операции OR над значениями, возвращаемыми всеми процессами.

  с: 1.8.10

  </details>

  **Реализация C:** [H5Pdxpl.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1961)

  Источник: [H5Ppublic.h:8477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8477) · [Адаптер LMX: document.lm2:55791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55791) · [H5Ppublic.h:8532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8532) · [Адаптер LMX: document.lm2:55791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55791)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e186c1865548ebda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51823)

  H5Pset_driver() устанавливает файловый драйвер driver_id для списка свойств доступа к файлу или передачи данных `plist_id` и предоставляет необязательную структуру, содержащую свойства, специфичные для драйвера, `driver_info.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver`](../../docs/core_catalog/bindings/document.lm2#L51823):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver(input_plist_id input_driver_id input_driver_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свойства драйвера будут скопированы в список свойств, а reference count на драйвер будет увеличен, что позволит вызывающей стороне закрыть идентификатор драйвера, но по-прежнему использовать список свойств.

  1.8.2 function, опубликованная в этом выпуске; в предыдущих выпусках эта function описывалась только в документации драйвера виртуального файла.

  -------------------------------------------------------------------------
  function: H5Pset_driver

  Цель: установить драйвер файла (DRIVER_ID) для списка свойств доступа к файлу (PLIST_ID) и предоставить необязательную структуру, содержащую свойства, специфичные для драйвера (DRIVER_INFO).  Свойства драйвера будут скопированы в список свойств, а reference count на драйвер будет увеличен, что позволит вызывающей стороне закрыть драйвер ID, но по-прежнему использовать список свойств.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1211)

  Источник: [H5Pfapl.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1194) · [H5Ppublic.h:4390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4390) · [Адаптер LMX: document.lm2:51811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51811)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e2d7b897a6fde860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L49226)

  H5Pset_driver_by_name() устанавливает файловый драйвер по имени driver_name для списка свойств доступа к файлу или передачи данных, plist_id, и предоставляет необязательную string, содержащую свойства, специфичные для драйвера, `driver_config.`. string свойств драйвера будет скопирована в список свойств.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver_by_name`](../../docs/core_catalog/bindings/document.lm2#L49226):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_name(input_plist_id input_driver_name input_driver_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если драйвер, указанный `driver_name`, в настоящее время не зарегистрирован, будет предпринята попытка загрузить драйвер как плагин.

  -------------------------------------------------------------------------
  function: H5Pset_driver_by_name

  Цель: Задайте имя драйвера файла (DRIVER_NAME) для списка свойств доступа к файлу (PLIST_ID) и укажите необязательную string, содержащую свойства, специфичные для драйвера (DRIVER_CONFIG).
  string свойств драйвера будет скопирована в список свойств.

  Если файловый драйвер, указанный DRIVER_NAME, в настоящее время не зарегистрирован, будет предпринята попытка загрузить драйвер как плагин.

  с: 1.14.0

  </details>

  **Реализация C:** [H5Pfapl.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1296)

  Источник: [H5Pfapl.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1278) · [H5Ppublic.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4419) · [Адаптер LMX: document.lm2:49213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4ab894822b099f7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46889)

  H5Pset_driver_by_value() устанавливает драйвер файла по значению driver_value для списка свойств доступа к файлу или передачи данных, plist_id, и предоставляет необязательную string, содержащую свойства, специфичные для драйвера, `driver_config.`. string свойств драйвера будет скопирована в список свойств.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_driver_by_value`](../../docs/core_catalog/bindings/document.lm2#L46889):**

  ```lm2
  document\hdf5\hdf5\H5Pset_driver_by_value(input_plist_id input_driver_value input_driver_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если драйвер, указанный `driver_value`, в настоящее время не зарегистрирован, будет предпринята попытка загрузить драйвер как плагин.

  -------------------------------------------------------------------------
  function: H5Pset_driver_by_value

  Цель: Установите значение драйвера файла (DRIVER_VALUE) для списка свойств доступа к файлу (PLIST_ID) и укажите необязательную string, содержащую свойства, специфичные для драйвера (DRIVER_CONFIG).
  string свойств драйвера будет скопирована в список свойств.

  Если файловый драйвер, указанный DRIVER_VALUE, в настоящее время не зарегистрирован, будет предпринята попытка загрузить драйвер как плагин.

  с: 1.14.0

  </details>

  **Реализация C:** [H5Pfapl.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1383)

  Источник: [H5Pfapl.c:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1365) · [H5Ppublic.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4444) · [Адаптер LMX: document.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46875)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5905af7e3411f59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46957)

  H5Pset_dxpl_mpio() устанавливает список свойств передачи данных `dxpl_id` для использования режима передачи `xfer_mode.`. Список свойств затем можно использовать для управления режимом передачи ввода-вывода во время операций ввода-вывода данных.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio`](../../docs/core_catalog/bindings/document.lm2#L46957):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio(input_dxpl_id input_xfer_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые режимы передачи: #H5FD_MPIO_INDEPENDENT (по умолчанию) и
  #H5FD_MPIO_COLLECTIVE.

  -------------------------------------------------------------------------
  function: H5Pset_dxpl_mpio

  Цель: настроить список свойств передачи данных DXPL_ID для использования режима передачи XFER_MODE. Список свойств затем можно использовать для управления режимом передачи ввода-вывода во время операций ввода-вывода данных. Допустимые режимы передачи:

  H5FD_MPIO_INDEPENDENT:
  Используйте независимый доступ к вводу/выводу (по умолчанию).

  H5FD_MPIO_COLLECTIVE:
  Используйте коллективный доступ к вводу-выводу.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmpio.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-542)

  Источник: [H5FDmpio.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-522) · [H5FDmpio.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:46946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_45afd92cbca1227d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46923)

  H5Pset_dxpl_mpio_chunk_opt() указывает, будет ли ввод-вывод выполняться как связанный ввод-вывод или как многочанковый ввод-вывод. Эта function переопределяет внутренний алгоритм библиотеки HDF5, определяющий, какой механизм использовать.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt`](../../docs/core_catalog/bindings/document.lm2#L46923):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt(input_dxpl_id input_opt_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда приложение использует коллективный ввод-вывод с фрагментированным storage, библиотека HDF5 обычно использует внутренний алгоритм, чтобы определить, должна ли эта операция ввода-вывода выполняться как один связанный ввод-вывод или как многочанковый ввод-вывод. H5Pset_dxpl_mpio_chunk_opt() предоставляется для того, чтобы приложение могло переопределить алгоритм библиотеки в обстоятельствах, когда библиотеке может не хватать информации, необходимой для принятия оптимального решения.

  H5Pset_dxpl_mpio_chunk_opt() работает путем установки одного из следующих flag в parameter `opt_mode`:
  - #H5FD_MPIO_CHUNK_ONE_IO - Выполнение одноканального фрагментированного ввода-вывода
  - #H5FD_MPIO_CHUNK_MULTI_IO - Выполнение многоблочного ввода-вывода

  Эта function работает путем установки соответствующего свойства в списке свойств передачи dataset `dxpl_id.`.

  Библиотека выполняет ввод-вывод указанным способом, если только она не определит, что низкоуровневый пакет MPI IO  не поддерживает запрошенное поведение; в таких случаях библиотека HDF5 будет внутренне использовать независимый ввод-вывод.

  Использование этой function не является обязательным.

  -------------------------------------------------------------------------
  function: H5Pset_dxpl_mpio_chunk_opt

  Цель: установить flag для выбора связанного ввода-вывода чанка или многочанкового ввода-вывода без участия в принятии решений внутри HDF5.

  Примечание. Библиотека будет выполнять ввод-вывод связанных фрагментов или многочанковый ввод-вывод без участия связи для процесса принятия решений.
  Библиотека не будет вести себя так, как она просит, только тогда, когда мы обнаружим, что низкоуровневый пакет MPI-IO  не поддерживает это.

  с: 1.8.0

  </details>

  **Реализация C:** [H5FDmpio.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-669)

  Источник: [H5FDmpio.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-652) · [H5FDmpio.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:46912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33bfd08bdd55a113).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L56602)

  H5Pset_dxpl_mpio_chunk_opt_num() устанавливает числовой порог для использования ввода-вывода связанных фрагментов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt_num`](../../docs/core_catalog/bindings/document.lm2#L56602):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(input_dxpl_id input_num_chunk_per_proc)
  ```

  <a id="worked-capi_7b8052692efb06bc"></a>
  **Пример на LMX · `H5Pset_dxpl_mpio_chunk_opt_num`**

  Проверим ответ HDF5 после `H5Pset_dxpl_mpio_chunk_opt_num`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_num(dxpl_id num_chunk_per_proc)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека рассчитает среднее количество фрагментов, выбранных каждым процессом при коллективном доступе к фрагментированному storage. Если число превышает пороговое значение, установленное в \p num_chunk_per_proc, библиотека будет использовать ввод-вывод связанного фрагмента; в противном случае для каждого фрагмента будет вызываться отдельный процесс ввода-вывода (многочанковый ввод-вывод).

  -------------------------------------------------------------------------
  function: H5Pset_dxpl_mpio_chunk_opt_num

  Цель: установить порог выполнения связанного чанка IO.

  Примечание. Если число превышает пороговое значение, установленное пользователем, библиотека будет выполнять ввод-вывод связанного фрагмента; в противном случае ввод-вывод будет выполняться для каждого фрагмента.

  с: 1.8.0

  </details>

  **Реализация C:** [H5FDmpio.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-710)

  Источник: [H5FDmpio.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-695) · [H5FDmpio.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:56592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56592)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7b8052692efb06bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L56618)

  H5Pset_dxpl_mpio_chunk_opt_ratio() устанавливает порог использования коллективного ввода-вывода на основе соотношения процессов с коллективным доступом к dataset с фрагментированным storage. Решение о том, использовать ли коллективный ввод-вывод, принимается для каждого блока.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_chunk_opt_ratio`](../../docs/core_catalog/bindings/document.lm2#L56618):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_chunk_opt_ratio(input_dxpl_id input_percent_num_proc_per_chunk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека рассчитает процент от общего числа процессов (коэффициент), который содержит выборки в каждом фрагменте. Если этот процент превышает порог, установленный в \p percent_proc_per_chunk, библиотека выполнит коллективный ввод-вывод для этого фрагмента; в противном случае для фрагмента будет выполняться независимый ввод-вывод.

  -------------------------------------------------------------------------
  function: H5Pset_dxpl_mpio_chunk_opt_ratio

  Цель: установить порог для выполнения коллективного ввода-вывода для каждого фрагмента.

  Примечание. Библиотека рассчитает процент количества выборок, удерживающих процессы, в каждом фрагменте. Если этот процент количества процессов в отдельном блоке превышает порог, установленный пользователем, библиотека будет выполнять коллективный ввод-вывод для этого фрагмента; в противном случае для этого фрагмента будет выполняться независимый ввод-вывод.

  с: 1.8.0

  </details>

  **Реализация C:** [H5FDmpio.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-754)

  Источник: [H5FDmpio.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-736) · [H5FDmpio.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:56606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_40ea1f89bb1681ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46941)

  H5Pset_dxpl_mpio_collective_opt() устанавливает список свойств передачи данных `dxpl_id` для использования режима передачи `opt_mode` при выполнении ввода-вывода.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dxpl_mpio_collective_opt`](../../docs/core_catalog/bindings/document.lm2#L46941):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dxpl_mpio_collective_opt(input_dxpl_id input_opt_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_dxpl_mpio_collective_opt() устанавливает список свойств передачи данных `dxpl_id` для использования режима передачи `opt_mode` при выполнении ввода-вывода. Это позволяет приложению указывать коллективный ввод-вывод на уровне интерфейса HDF5 (с помощью процедуры H5Pset_dxpl_mpio() API ), одновременно контролируя, выполняется ли фактический ввод-вывод коллективно (например, через MPI_File_write_at_all) или независимо (например, через MPI_File_write_at). Если для параметра коллективности на уровне интерфейса HDF5 (установленного с помощью H5Pset_dxpl_mpio()) не установлено значение H5FD_MPIO_COLLECTIVE, этот параметр будет игнорироваться.

  Допустимые режимы передачи: #H5FD_MPIO_COLLECTIVE_IO (по умолчанию) и
  #H5FD_MPIO_INDIVIDUAL_IO.

  -------------------------------------------------------------------------
  function: H5Pset_dxpl_mpio_collective_opt

  Цель: настроить список свойств передачи данных DXPL_ID для использования режима передачи OPT_MODE во время ввода-вывода. Это позволяет приложению указывать коллективный ввод-вывод на уровне интерфейса HDF5 (с помощью процедуры H5Pset_dxpl_mpio), одновременно контролируя, выполняется ли фактический ввод-вывод коллективно (например, через MPI_File_write_at_all) или независимо (например, через MPI_File_write_at).

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmpio.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-626)

  Источник: [H5FDmpio.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-609) · [H5FDmpio.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:46928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46928)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7616d24c6fd8e28e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43273)

  fapl_id, будет использоваться при доступе к целевому файлу внешней ссылки, связанной с `lapl_id.`.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_fapl`](../../docs/core_catalog/bindings/document.lm2#L43273):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_fapl(input_lapl_id input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_elink_fapl

  Назначение: устанавливает список свойств доступа к файлу для доступа по ссылке.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plapl.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1003)

  Источник: [H5Plapl.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-993) · [H5Ppublic.h:9641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9641) · [Адаптер LMX: document.lm2:43264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_772b3803a43001f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L56232)

  H5Pset_fapl_core() изменяет список свойств доступа к файлам для использования драйвера #H5FD_CORE.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_core`](../../docs/core_catalog/bindings/document.lm2#L56232):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_core(input_fapl_id input_increment input_backing_store)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйвер #H5FD_CORE позволяет приложению работать с файлом в memory, ускоряя чтение и запись, поскольку доступ к диску не осуществляется. Содержимое файла хранится только в memory до тех пор, пока файл не будет закрыт. parameter \p backing_store определяет, будет ли когда-либо записываться содержимое файла на диск.

  приращение указывает приращение, на которое должна увеличиваться выделенная memory каждый раз, когда требуется больше memory.

  При использовании H5Fcreate() для создания файла дампа, если для \p backing_store установлено значение 1 (true), содержимое файла сбрасывается в файл с тем же именем, что и этот основной файл, когда файл закрывается или доступ к файлу прекращается в memory.

  Приложению разрешено открывать существующий файл с драйвером #H5FD_CORE. При использовании H5Fopen() для открытия существующего файла, если для \p backing_store установлено значение 1 (true), а для `flags` для H5Fopen() установлено значение
  #H5F_ACC_RDWR, любые изменения в содержимом файла сохраняются в файле при его закрытии. Если для `backing_store` установлено значение 0 (false), а для flag \c для H5Fopen() установлено значение #H5F_ACC_RDWR, любые изменения в содержимом файла будут потеряны при закрытии файла. Если flag H5Fopen() установлены на #H5F_ACC_RDONLY, никакие изменения файла не допускаются ни в memory, ни в файле.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_core

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_CORE, определенный в этом исходном файле.  INCREMENT указывает, насколько увеличивать memory каждый раз, когда нам нужно больше.

  Примечание. В настоящее время этот драйвер не может создавать или открывать файлы семейства или несколько файлов.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDcore.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-583)

  Источник: [H5FDcore.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-571) · [H5FDcore.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:56220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05767aad8d113360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L56510)

  H5Pset_fapl_direct() устанавливает список свойств доступа к файлам `fapl_id` для использования драйвера прямого ввода-вывода #H5FD_DIRECT. С помощью этого драйвера данные записываются в файл или считываются из него синхронно, без кэширования системой.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_direct`](../../docs/core_catalog/bindings/document.lm2#L56510):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_direct(input_fapl_id input_alignment input_block_size input_cbuf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файловые системы обычно требуют alignment адреса данных в memory, адреса файла и размера данных. Драйвер прямого ввода-вывода библиотеки HDF5 способен обрабатывать невыровненные данные, однако это потребует некоторых дополнительных ресурсов memory и может замедлить производительность. Чтобы повысить производительность, используйте системную function \p posix_memalign для alignment buffer данных в memory и function HDF5 H5Pset_alignment() для alignment данных в файле.

  Однако имейте в виду, что выровненный ввод-вывод данных может привести к тому, что файл HDF5 будет больше, чем фактический размер данных, который в противном случае потребовался бы, поскольку в противном случае alignment может оставить некоторые дыры в файле.

  alignment определяет необходимую границу alignment в memory.

  block_size определяет размер блока файловой системы. Значение 0 (ноль) означает использование значения по умолчанию библиотеки HDF5, равного 4 КБ.

  cbuf_size определяет размер buffer копирования.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_direct

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_DIRECT, определенный в этом исходном файле.  Специальных свойств драйвера нет.

  с: 1.8.0

  </details>

  **Реализация C:** [H5FDdirect.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=ru#line-219)

  Источник: [H5FDdirect.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.c&lang=ru#line-207) · [H5FDdirect.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdirect.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:56497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5bb5f96ff48cc90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L52630)

  H5Pset_fapl_family() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера семейства.

  **Результат:** \herr_t

  Успех: Неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_family`](../../docs/core_catalog/bindings/document.lm2#L52630):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_family(input_fapl_id input_memb_size input_memb_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  memb_size — размер каждого элемента файла в byte. Этот размер будет сохранен в файле, когда список свойств `fapl_id` будет использоваться для создания нового файла. Если `fapl_id` используется для открытия существующего файла, memb_size должен быть равен исходному размеру, сохраненному в файле. Если `memb_size` не соответствует сохраненному размеру, будет возвращено сообщение об ошибке с указанием правильного размера элемента. Если какой-либо пользователь не знает исходный размер, можно передать #H5F_FAMILY_DEFAULT. Библиотека получит сохраненный размер.

  memb_fapl_id — идентификатор списка свойств доступа к файлам, который будет использоваться для каждого member семейства.

  Драйвер файлов семейства использует \TText{snprintf} для генерации имен файлов-member, передавая номер member как unsigned int.  Поэтому имя файла, используемое с файловым драйвером семейства, должно содержать один спецификатор format {printf}, который указывает переменную правильной ширины и создает уникальные string для каждого номера member, передаваемого в качестве parameter в snprintf. Например, можно вставить \TText{%06d} в string имени файла. В string не должно быть других спецификаторов format.

  Если этот файловый драйвер предназначен для исходного файла виртуального dataset (VDS) сопоставления в стиле \TText{printf}, необходимо соблюдать особую осторожность. В этом случае код VDS сначала расширяет имя файла с помощью \TText{snprintf}, а затем — драйвера семейства. Это означает, что хотя спецификатор format для номера блока VDS вставляется нормально, спецификатор format для номера member драйвера файла семейства должен быть экранирован, чтобы он распознавался как спецификатор format только при втором запуске через \TText{snprintf}. В качестве примера можно использовать \TText{%%06d} в качестве спецификатора format номера файла-member в имени исходного файла.

  1.8.0 Поведение parameter `memb_size` было изменено.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_family

  Цель: устанавливает список свойств доступа к файлам FAPL_ID для использования семейного драйвера. MEMB_SIZE — это размер в byte каждого member файла (используется только при создании нового файла), а MEMB_FAPL_ID — это список свойств доступа к файлу, который будет использоваться для каждого member семейства.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDfamily.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=ru#line-328)

  Источник: [H5FDfamily.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.c&lang=ru#line-312) · [H5FDfamily.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDfamily.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:52618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2ce4d96b83a40458).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53426)

  H5Pset_fapl_hdfs() изменяет список свойств доступа к файлам для использования драйвера #H5FD_HDFS.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_hdfs`](../../docs/core_catalog/bindings/document.lm2#L53426):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_hdfs(input_fapl_id input_fa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_fapl_hdfs

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_HDFS, определенный в этом исходном файле.  Все свойства, специфичные для драйвера, передаются как pointer на соответствующим образом инициализированный instance H5FD_hdfs_fapl_t.

  с: 1.10.6

  </details>

  **Реализация C:** [H5FDhdfs.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=ru#line-572)

  Источник: [H5FDhdfs.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.c&lang=ru#line-559) · [H5FDhdfs.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDhdfs.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:53417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53417)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a1365e8796df1e5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53457)

  H5Pset_fapl_ioc() изменяет список свойств доступа к файлам для использования драйвера #H5FD_IOC.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ioc`](../../docs/core_catalog/bindings/document.lm2#L53457):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ioc(input_fapl_id input_vfd_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйвер #H5FD_IOC — это эталонная реализация файлового драйвера "I/O concentrator", который работает совместно с драйвером #H5FD_SUBFILING и обеспечивает серверную часть ввода-вывода для обслуживания запросов ввода-вывода к подфайлам.

  Обычно приложению HDF5 не требуется напрямую вызывать эту подпрограмму.
  Драйвер #H5FD_IOC обычно устанавливается как побочный эффект приложения HDF5 с использованием драйвера #H5FD_SUBFILING, но эта процедура предоставляется на тот случай, если приложение желает вручную настроить драйвер #H5FD_IOC.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_ioc

  Цель: устанавливает список свойств доступа к файлам для использования драйвера IOC.

  примечание: parameter `vfd_config` может быть NULL. В этом случае драйвер будет установлен с настройками по умолчанию. Обратите внимание, что в этом случае предполагается, что родительский драйвер #H5FD_SUBFILING также был настроен с настройками по умолчанию.
  Если два драйвера различаются по parameter конфигурации, поведение приложения может отличаться от ожидаемого.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDioc.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-314)

  Источник: [H5FDioc.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.c&lang=ru#line-304) · [H5FDioc.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDioc.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:53448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8890d6cbd20222c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L51563)

  H5Pset_fapl_log() изменяет список свойств доступа к файлам для использования драйвера журналирования #H5FD_LOG. Драйвер виртуального файла регистрации (VFD) представляет собой клон стандартного драйвера SEC2 (#H5FD_SEC2) с дополнительными возможностями для регистрации показателей и активности VFD в файл.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_log`](../../docs/core_catalog/bindings/document.lm2#L51563):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_log(input_fapl_id input_logfile input_flags input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  logfile — имя файла, в который должны записываться записи журнала.

  Действия, подлежащие регистрации, указываются в parameter `flags` с использованием предопределенных констант, описанных в следующей таблице. Несколько flag можно установить с помощью логического `OR`, содержащегося в круглых скобках. Например, места чтения и записи журнала будут указаны как {(H5FD_LOG_LOC_READ|H5FD_LOG_LOC_WRITE)}.

  <table>
  <caption>Table1: flag журналирования</caption>
  <tr>
  <td>
  #H5FD_LOG_LOC_READ
  </td>
  <td rowspan="3">
  Отслеживайте местоположение и длину каждой операции чтения, записи или поиска.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_LOC_WRITE</td></tr>
  <tr><td>#H5FD_LOG_LOC_SEEK</td></tr>
  <tr>
  <td>
  #H5FD_LOG_LOC_IO
  </td>
  <td>
  Отслеживайте все местоположения и длину входов/выходов. Логический эквивалент следующего:
  {(#H5FD_LOG_LOC_READ | #H5FD_LOG_LOC_WRITE | #H5FD_LOG_LOC_SEEK)} </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_FILE_READ
  </td>
  <td rowspan="2">
  Отслеживайте количество раз, когда каждый byte читается или записывается.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_FILE_WRITE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_FILE_IO
  </td>
  <td>
  Отслеживайте количество операций чтения и записи каждого byte. Логический эквивалент следующего:
  {(#H5FD_LOG_FILE_READ | #H5FD_LOG_FILE_WRITE)} </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_FLAVOR
  </td>
  <td>
  Отслеживайте type или разновидность информации, хранящейся в каждом byte.
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_NUM_READ
  </td>
  <td rowspan="4">
  Отслеживайте общее количество происходящих операций чтения, записи, поиска или усечения.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_NUM_WRITE</td></tr>
  <tr><td>#H5FD_LOG_NUM_SEEK</td></tr>
  <tr><td>#H5FD_LOG_NUM_TRUNCATE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_NUM_IO
  </td>
  <td>
  Отслеживайте общее количество всех type операций ввода-вывода. Логический эквивалент следующего:
  {(#H5FD_LOG_NUM_READ | #H5FD_LOG_NUM_WRITE | #H5FD_LOG_NUM_SEEK | #H5FD_LOG_NUM_TRUNCATE)} </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_TIME_OPEN
  </td>
  <td rowspan="6">
  Отслеживайте время, затраченное на операции открытия, статистики, чтения, записи, поиска или закрытия.
  </td>
  </tr>
  <tr><td>#H5FD_LOG_TIME_STAT</td></tr>
  <tr><td>#H5FD_LOG_TIME_READ</td></tr>
  <tr><td>#H5FD_LOG_TIME_WRITE</td></tr>
  <tr><td>#H5FD_LOG_TIME_SEEK</td></tr>
  <tr><td>#H5FD_LOG_TIME_CLOSE</td></tr>
  <tr>
  <td>
  #H5FD_LOG_TIME_IO
  </td>
  <td>
   Отслеживайте время, затраченное на каждую из вышеперечисленных операций. Логический эквивалент следующего:
  {(#H5FD_LOG_TIME_OPEN | #H5FD_LOG_TIME_STAT | #H5FD_LOG_TIME_READ | #H5FD_LOG_TIME_WRITE |
  #H5FD_LOG_TIME_SEEK | #H5FD_LOG_TIME_CLOSE)} </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_ALLOC
  </td>
  <td>
   Отслеживайте распределение места в файле.
  </td>
  </tr>
  <tr>
  <td>
  #H5FD_LOG_ALL
  </td>
  <td>
  Отслеживать все. Логический эквивалент следующего:
  {(#H5FD_LOG_ALLOC | #H5FD_LOG_TIME_IO | #H5FD_LOG_NUM_IO | #H5FD_LOG_FLAVOR | #H5FD_LOG_FILE_IO |
  #H5FD_LOG_LOC_IO)} </td>
  </tr>
  </table>
  Драйвер регистрации может отслеживать, сколько раз каждый byte в файле считывается или записывается (используя #H5FD_LOG_FILE_READ и #H5FD_LOG_FILE_WRITE), а также какие данные находятся в этом месте (например, метаданные, необработанные данные; используя
  #H5FD_LOG_FLAVOR). Эта информация отслеживается во внутренних buffer размером buf_size, который должен быть не меньше максимального размера в byte файла, записываемого в журнал, пока используется драйвер журнала.\n Для каждого из #H5FD_LOG_FILE_READ будет создан один buffer размера buf_size,
  #H5FD_LOG_FILE_WRITE и #H5FD_LOG_FLAVOR, когда эти flag установлены; эти buffer не будут расти по мере увеличения размера файла.

  Выход:
  В этом разделе описывается драйвер журналирования (LOG VFD) output).\n В таблице ниже описываются выходные данные различных flag драйвера журналирования и вызовов function. За таблицей следует список допустимых значений, описывающих type хранимых данных.
  <table>
  <caption>Table2: Вывод журнала </caption>
  <tr>
  <th>Flag</th><th>VFD Call</th><th>Вывод и комментарии </th>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_READ</td>
  <td>Read</td>
  <td>
  {%10a-%10a (%10Zu byte) (%s) Чтение}\n\n Начальная позиция\n Конечная позиция\n Число byte\n Вариант чтения\n\n Добавляет \TText{(\%f s)} и время поиска, если также установлен #H5FD_LOG_TIME_SEEK.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_READ</td>
  <td>Ошибка чтения</td>
  <td>
  {Ошибка! Чтение: %10a-%10a (%10Zu byte)}\n\n Те же parameter, что и при вводе без ошибок.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_WRITE</td>
  <td>Write</td>
  <td>
  {%10a-%10a (%10Zu byte) (%s) Записано}\n\n Начальная позиция\n Конечная позиция\n Количество byte\n Вариант записи\n\n Добавляет \TText{(\%f s)} и время поиска, если Также установлен #H5FD_LOG_TIME_SEEK.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_WRITE</td>
  <td>Ошибка записи</td>
  <td>
  {Ошибка! Запись: %10a-%10a (%10Zu byte)}\n\n Те же parameter, что и при вводе без ошибок.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_LOC_SEEK</td>
  <td>Read, Write</td>
  <td>
  {Искать: от %10a до %10a}\n\n Начальная позиция\n Конечная позиция\n\n Добавляет \TText{(\%f s)} и время поиска, если также установлен #H5FD_LOG_TIME_SEEK.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FILE_READ</td>
  <td>Close</td>
  <td>
  Начинается с:\n Дамп прочитанной информации ввода-вывода\n\n Затем для каждого диапазона идентичных значений есть эта строка:\n {Addr %10-%10 (%10lu byte) считывается из %3d times}\n\n Начальный адрес\n Конечный адрес\n Количество byte\n Число раз чтения\n\n
  Примечание. buffer данных сканируется, и каждый диапазон идентичных значений получает одну запись в файле журнала для экономии места и облегчения чтения.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FILE_WRITE</td>
  <td>Close</td>
  <td>
  Начинается с:\n Дамп считанной информации ввода-вывода\n\n Затем для каждого диапазона идентичных значений есть эта строка:\n {Addr %10-%10 (%10lu byte), записанная в %3d times}\n\n Начальный адрес\n Конечный адрес\n Количество byte\n Количество записанных раз\n\n
  Примечание. buffer данных сканируется, и каждый диапазон идентичных значений получает одну запись в файле журнала для экономии места и облегчения чтения.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_FLAVOR</td>
  <td>Close</td>
  <td>
  Начинается с:\n Дамп информации о вариантах ввода-вывода\n\n Затем для каждого диапазона идентичных значений есть эта строка:\n {Addr %10-%10 (%10lu bytes) аромат равен %s}\n\n Начало адрес\n Конечный адрес\n Количество byte\n Вариант\n\n
  Примечание. buffer данных сканируется, и каждый диапазон идентичных значений получает одну запись в файле журнала для экономии места и облегчения чтения.
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_READ</td>
  <td>Close</td>
  <td>
  Общее количество операций чтения: \TText{%11u} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_WRITE</td>
  <td>Close</td>
  <td>
  Общее количество операций записи: \TText{%11u} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_SEEK</td>
  <td>Close</td>
  <td>
  Общее количество операций поиска: \TText{%11u} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_NUM_TRUNCATE</td>
  <td>Close</td>
  <td>
  Общее количество операции усечения: \TText{%11u} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_OPEN</td>
  <td>Open</td>
  <td>
  Open заняло: \TText{(\%f s)} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_READ</td>
  <td>Close, Read</td>
  <td>
  Общее время чтения операции: \TText{\%f s}\n\n
  См. также: #H5FD_LOG_LOC_READ
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_WRITE</td>
  <td>Close, Write</td>
  <td>
  Общее время операций записи: \TText{\%f s}\n\n См. также: #H5FD_LOG_LOC_WRITE
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_SEEK</td>
  <td>Close, Read, Write</td>
  <td>
  Общее время операций записи: \TText{\%f s}\n\n См. также: #H5FD_LOG_LOC_SEEK или #H5FD_LOG_LOC_WRITE
  </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_CLOSE</td>
  <td>Close</td>
  <td>
  Close заняло: \TText{(\%f s)} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_TIME_STAT</td>
  <td>Open</td>
  <td>
  Stat принял: \TText{(\%f s)} </td>
  </tr>
  <tr>
  <td>#H5FD_LOG_ALLOC</td>
  <td>Alloc</td>
  <td>
  {%10-%10 (%10Hu byte) (\%s) Выделено}\n\n Начало address space\n Конец address space\n Общий размер выделения\n Вариант выделения </td>
  </tr>
  </table>

  Вкусы:
  \Emph{аромата} описывает type хранимой информации. В следующей таблице перечислены варианты, которые появляются в выводе журнала, и кратко описан каждый из них.
  Эти термины представлены здесь для помощи в построении анализаторов сообщений журнала; полное описание выходит за рамки данного документа.
  <table>
  <caption>Table3: варианты зарегистрированных данных</caption>
  <tr>
  <th>Flavor</th><th>Description</th>
  </tr>
  <tr>
  <td>#H5FD_MEM_NOLIST</td>
  <td>Error value</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DEFAULT</td>
  <td>Значение еще не установлено.\n Также может быть datatype, установленный в большем выделении которые будут выделены библиотекой.</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_SUPER</td>
  <td>Данные суперблока</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_BTREE</td>
  <td>B-дерево данных</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DRAW</td>
  <td>Необработанные данные (например, содержимое dataset)</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_GHEAP</td>
  <td>Глобальные данные heap</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_LHEAP</td>
  <td>Локальные данные heap</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_OHDR</td>
  <td>Данные заголовка object</td>
  </tr>
  </table>

  1.8.7 parameter flags был изменен с \TText{unsigned int} в \TText{unsigned long long}.
  Реализация #H5FD_LOG_TIME_OPEN, #H5FD_LOG_TIME_READ,
  flag #H5FD_LOG_TIME_WRITE и #H5FD_LOG_TIME_SEEK завершены.
  Добавлены новые flag: #H5FD_LOG_NUM_TRUNCATE и #H5FD_LOG_TIME_STAT.
  1.6.0 . parameter `verbosity` удален.
  Добавлены два новых parameter: `flags` type \TText{unsigned} и buf_size type \TText{size_t}.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_log

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_LOG, определенный в этом исходном файле.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDlog.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.c&lang=ru#line-259)

  Источник: [H5FDlog.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.c&lang=ru#line-248) · [H5FDlog.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDlog.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:51548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51548)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_445019f7f08459b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53524)

  H5Pset_fapl_mirror() изменяет список свойств доступа к файлам для использования драйвера #H5FD_MIRROR.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_mirror`](../../docs/core_catalog/bindings/document.lm2#L53524):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mirror(input_fapl_id input_fa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_fapl_mirror

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер зеркала (H5FD_MIRROR), определенный в этом исходном файле.

  с: 1.10.7

  </details>

  **Реализация C:** [H5FDmirror.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=ru#line-1278)

  Источник: [H5FDmirror.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.c&lang=ru#line-1268) · [H5FDmirror.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmirror.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:53515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec440af50abd95f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L48039)

  H5Pset_fapl_mpio() сохраняет предоставленные пользователем parameter MPI IO \p comm для коммуникатора и `info` для информации в списке свойств доступа к файлу `fapl_id.`. Этот список свойств затем можно использовать для создания и/или открытия файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_mpio`](../../docs/core_catalog/bindings/document.lm2#L48039):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_mpio(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_fapl_mpio() доступен только в параллельной библиотеке HDF5 и не является коллективной function.

  comm — это коммуникатор MPI, используемый для открытия файла, как определено в `MPI_File_open` из MPI. Эта function создает дубликат коммуникатора, поэтому изменения в `comm` после возврата вызова этой function не влияют на список свойств доступа к файлу.

  info — это object Info MPI, который будет использоваться для открытия файла, как определено в MPI_File_open() из MPI. Эта function создает дубликат object Info, поэтому изменения object Info после возврата вызова function не окажут влияния на список свойств доступа к файлу.

  Если список свойств доступа к файлу уже содержит ранее установленные значения коммуникатора и Info, эти значения будут заменены, а старый коммуникатор и object Info будут освобождены.

  1.4.5 Обработка object MPI Communicator и Info изменена в этом выпуске. Дубликат каждого из них теперь хранится в списке свойств вместо pointer на каждый из них.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_mpio

  Цель: сохранить предоставленные пользователем данные и информацию о коммуникаторе MPIO в списке свойств доступа к файлу FAPL_ID, который затем можно использовать для создания и/или открытия файла.  Эта function доступна только в параллельной библиотеке HDF5 и не является коллективной.

  comm — это коммуникатор MPI, который будет использоваться для открытия файла, как определено в MPI_FILE_OPEN из MPI. Эта function создает дубликат связи. Любые изменения в comm после возврата вызова этой function не влияют на список свойств доступа.

  info — это информационный object MPI, который будет использоваться для открытия файла, как определено в MPI_FILE_OPEN из MPI. Эта function создает дубликат информации. Любое изменение информации после возврата вызова этой function не влияет на список свойств доступа.

  Если fapl_id ранее установил значения comm и info, они будут заменены, а старый коммуникатор и object Info будут освобождены.

  Примечание. Кэширование фрагментов необработанного dataset в настоящее время не поддерживается при использовании этого файлового драйвера в режиме чтения/записи. Все вызовы H5Dread() и H5Dwrite() будут обращаться к диску напрямую, а H5Pset_cache() и H5Pset_chunk_cache() не будут влиять на производительность.\n Кэширование фрагментов необработанного dataset поддерживается, когда этот драйвер используется в режиме read-only.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmpio.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-420)

  Источник: [H5FDmpio.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.c&lang=ru#line-391) · [H5FDmpio.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmpio.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:48025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1f72049abd7aa781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L54339)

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

  **Форма вызова [`H5Pset_fapl_multi`](../../docs/core_catalog/bindings/document.lm2#L54339):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_multi(input_fapl_id input_memb_map input_memb_fapl input_memb_name input_memb_addr input_relax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Многофайловый драйвер позволяет записывать различные type данных и метаданных HDF5 в отдельные файлы. Эти файлы рассматриваются библиотекой HDF5 и приложением как один виртуальный файл HDF5 с одним файловым address space HDF5. type данных, которые можно разбить на отдельные файлы, включают необработанные данные, суперблок, данные B-дерева, глобальные данные heap, локальные данные heap и заголовки object. По усмотрению программиста в один и тот же файл могут быть записаны два или более type данных, тогда как данные других type записываются в отдельные файлы.

  array `memb_map` сопоставляет type использования memory с другими type использования memory и представляет собой механизм, позволяющий вызывающей стороне указать, сколько файлов создается. array содержит записи #H5FD_MEM_NTYPES, которые представляют собой либо значение #H5FD_MEM_DEFAULT, либо type использования memory. Количество уникальных значений определяет количество открываемых файлов.

  array `memb_fapl` содержит список свойств для каждого type использования memory, который будет связан с файлом.

  array `memb_name` должен быть генератором имен (format в стиле {printf} с \TText{%%s}, который будет заменен именем, переданным в H5FDopen(), обычно из H5Fcreate() или H5Fopen()). В string не должно быть других спецификаторов format.

  array `memb_addr` определяет offset в виртуальном address space от 0 (ноль) до #HADDR_MAX, с которых начинается каждый type хранения данных.

  Если для `relax` установлено значение 1 (true), то открытие существующего файла для доступа read-only не завершится ошибкой, если некоторые элементы файла отсутствуют. Это позволяет получить доступ к файлу в ограниченном смысле, если доступны только метаданные.

  Значения по умолчанию для каждого из необязательных argument следующие:
  <table>
  <tr>
  <td>`memb_map`</td>
  <td>Карта элементов по умолчанию содержит значение #H5FD_MEM_DEFAULT для каждого элемента. </td>
  </tr>
  <tr>
  <td>
  memb_fapl
  </td>
  <td>
  Значение по умолчанию — #H5P_DEFAULT для каждого элемента.
  </td>
  </tr>
  <tr>
  <td>
  memb_name
  </td>
  <td>
  string по умолчанию — \TText{%%s-X.h5}, где `X` — одна из следующих букв:
  - `s` для #H5FD_MEM_SUPER
  - `b` для #H5FD_MEM_BTREE
  - `r` для #H5FD_MEM_DRAW
  - `g` для #H5FD_MEM_GHEAP
  - `l` для #H5FD_MEM_LHEAP
  - `o` для #H5FD_MEM_OHDR
  </td>
  </tr>
  <tr>
  <td>
  memb_addr
  </td>
  <td>
  Настройка по умолчанию заключается в том, что address space разделено поровну между всеми элементами:
  - #H5FD_MEM_SUPER \TText{-> 0 * (HADDR_MAX/6)}
  - #H5FD_MEM_BTREE \TText{-> 1 * (HADDR_MAX/6)}
  - #H5FD_MEM_DRAW \TText{-> 2 * (HADDR_MAX/6)}
  - #H5FD_MEM_GHEAP \TText{-> 3 * (HADDR_MAX/6)}
  - #H5FD_MEM_LHEAP \TText{-> 4 * (HADDR_MAX/6)}
  - #H5FD_MEM_OHDR \TText{-> 5 * (HADDR_MAX/6)} </td>
  </tr>
  </table>

  Пример:
  В следующем примере кода создается список свойств доступа к нескольким файлам, который разделяет данные на мета- и необработанные файлы, каждый из которых составляет половину адреса:\n

  type parameter 1.6.3 `memb_name`  изменен на \TText{const char* const*}.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_multi

  Назначение: устанавливает список свойств доступа к файлам FAPL_ID для использования мультидрайвера. array MEMB_MAP сопоставляет type использования memory с другими type использования memory и представляет собой механизм, который позволяет вызывающей стороне указать, сколько файлов создается. array содержит записи H5FD_MEM_NTYPES, которые представляют собой либо значение H5FD_MEM_DEFAULT, либо type использования memory, а количество уникальных значений определяет количество открываемых файлов.

  Для каждого type использования memory, который будет связан с файлом, array MEMB_FAPL должен иметь список свойств, а array MEMB_NAME должен быть генератором имен (format в стиле printf с %s, который будет заменен именем, переданным в H5FDopen(), обычно из H5Fcreate() или H5Fopen()).

  Если установлен RELAX, открытие существующего файла для доступа read-only не завершится ошибкой, если некоторые элементы файла отсутствуют.  Это позволяет получить доступ к файлу в ограниченном смысле, если доступны только метаданные.

  Значения по умолчанию. Значения по умолчанию для каждого из необязательных argument:

  H5FD_MEM_DEFAULT для каждого элемента.

  буквы `s' (H5FD_MEM_SUPER),
  `b' (H5FD_MEM_BTREE), `r' (H5FD_MEM_DRAW), `g' (H5FD_MEM_GHEAP), 'l' (H5FD_MEM_LHEAP),
  `o' (H5FD_MEM_OHDR).

  Пример: Чтобы настроить список свойств доступа к нескольким файлам, который разделяет данные на мета- и необработанные файлы, каждый из которых представляет собой 1/2  address space, можно сказать:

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

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmulti.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-295)

  Источник: [H5FDmulti.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-221) · [H5FDmulti.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:54320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e91f2858a48ec7d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L54355)

  -------------------------------------------------------------------------- H5Pset_fapl_onion() устанавливает structure H5FD_onion_fapl_info_t для списка свойств доступа к файлу, который установлен для лукового драйвера VFD.

  **Результат:** \herr_t

  Успех: неотрицательное значение (SUCCEED).
  Сбой: отрицательное значение (FAIL).
  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_onion`](../../docs/core_catalog/bindings/document.lm2#L54355):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_onion(input_fapl_id input_fa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -----------------------------------------------------------------------------
  function: H5Pset_fapl_onion

  Цель Установите список свойств доступа к файлам по адресу `fapl_id`, чтобы использовать драйвер виртуального файла Onion с заданной конфигурацией.
  Информационная structure может быть изменена или удалена после этого вызова, поскольку ее содержимое копируется в FAPL.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDonion.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-311)

  Источник: [H5FDonion.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-298) · [H5FDonion.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:54344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a83583a781106f70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L54369)

  ------------------------------------------------------------------------- function: H5Pset_fapl_ros3

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3`](../../docs/core_catalog/bindings/document.lm2#L54369):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3(input_fapl_id input_fa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_ROS3, определенный в этом исходном файле.

  Примечание. Начиная с HDF5 2.0.0, , это побочный эффект вызова этой function: если размер страничного buffer не установлен в fapl_id, он устанавливается на 64 MiB.
  Чтобы установить другой размер buffer страницы, просто вызовите H5Pset_page_buffer() с fapl_id и желаемым размером buffer страницы.
  Чтобы отключить buffer страницы, вызовите H5Pset_page_buffer() с размером 0. Отключение страничного buffer с помощью драйвера ROS3 может привести к серьезному снижению производительности.

  </details>

  **Реализация C:** [H5FDros3.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-430)

  Источник: [H5FDros3.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-420) · [H5FDros3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:54360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25c4d6428b1afe4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L56468)

  H5Pset_fapl_ros3_block_caching() устанавливает parameter, управляющие тем, как драйвер #H5FD_ROS3 кэширует ввод-вывод, чтобы уменьшить количество запросов к S3. По умолчанию драйвер #H5FD_ROS3 выполняет ввод-вывод большими блоками фиксированного размера (по умолчанию #HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE byte), которые кэшируются в memory и используются для обслуживания запросов ввода-вывода. Эту function можно использовать для изменения parameter по умолчанию, чтобы они лучше соответствовали определенному шаблону ввода-вывода.

  **Результат:** SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_block_caching`](../../docs/core_catalog/bindings/document.lm2#L56468):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_block_caching(input_fapl_id input_block_size input_block_cache_size input_lock_superblock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для `block_size` макрос #HDF5_ROS3_VFD_DEFAULT_BLOCK_SIZE можно использовать, чтобы указать, что желателен размер блока по умолчанию. Для `block_cache_size` макрос #HDF5_ROS3_VFD_DEFAULT_BLOCK_CACHE_SIZE можно использовать, чтобы указать, что желателен размер блочного cache по умолчанию. Установка для `block_size` или block_cache_size значения 0 отключит кэширование блоков ввода-вывода в драйвере #H5FD_ROS3. Это может быть полезно для чтения небольших объемов данных из файла, когда значение `block_size` по умолчанию намного больше, чем объем считываемых данных.

  block_cache_size — это верхний предел количества byte, которые будут выделены для кэширования блоков ввода-вывода, исключая небольшое количество дополнительных byte метаданных, выделяемых для каждого блока. cache блоков будет хранить только целые блоки, поэтому для `block_cache_size` должно быть установлено значение, кратное `block_size.`. Если для `block_cache_size` указано значение меньше, чем `block_size`,
  block_size , оно будет уменьшено до `block_cache_size`, и блочный cache будет содержать только один кэшированный блок ввода-вывода.

  lock_superblock определяет, следует ли блокировать блок ввода-вывода, содержащий метаданные суперблока файла, в cache блоков и предотвращать его вытеснение при попытке освободить место для других блоков ввода-вывода. В зависимости от структуры файла это может быть полезно для хранения определенных часто используемых метаданных в блочном cache.

  Значение, выбранное для `block_size`, предполагает компромисс между количеством запросов S3, которые может выдать драйвер #H5FD_ROS3, и количеством byte, которые могут быть переданы.
  перенесены в результате этих запросов. Большие значения `block_size` могут привести к меньшему количеству запросов S3, одновременно потенциально увеличивая общее количество передаваемых byte, если кэшируется больше данных, чем необходимо. Если block_cache_size слишком мал, блоки ввода-вывода могут быть исключены из cache блоков и повторно кэшированы позже, что может привести к передаче значительно большего количества byte, чем размер файла.

  Значение, выбранное для `block_cache_size`, предполагает компромисс между производительностью
  и использование memory: большие значения `block_cache_size` приводят к использованию большего объема memory для кэширования большего количества блоков ввода-вывода.

  block_size, это приведет к тому, что блок ввода-вывода, содержащий метаданные суперблока файла, не будет заблокирован в cache блоков ввода-вывода. В этом случае block_size должен быть соответствующим образом скорректирован, чтобы его размер был не меньше размера пользовательского блока плюс несколько byte для метаданных суперблока.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_ros3_block_caching

  Цель: Устанавливает parameter кэширования блоков ввода-вывода для ros3 VFD.

  Примечание. Драйвер #H5FD_ROS3 выполняет кэширование блоков ввода-вывода только в том случае, если файл не использует выделение пространства подкачки. Если файл использует постраничное выделение файлового пространства, вместо этого будет использоваться существующий в библиотеке механизм буферизации страниц.
  предупреждение: если для `lock_superblock` указано значение `true`, предполагается, что первый блок ввода-вывода, кэшируемый при попытке найти суперблок файла, содержит метаданные суперблока. Если файл содержит пользовательский блок размером не меньше
  с: 2.2.0

  </details>

  **Реализация C:** [H5FDros3.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1059)

  Источник: [H5FDros3.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-1050) · [H5FDros3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:56450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce4dff3e40e94fa7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L48126)

  H5Pset_fapl_ros3_endpoint() изменяет существующий список свойств доступа к файлам, который используется драйвером #H5FD_ROS3, добавляя или обновляя конечную точку URL списка свойств.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_endpoint`](../../docs/core_catalog/bindings/document.lm2#L48126):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_endpoint(input_fapl_id input_endpoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_fapl_ros3_endpoint() изменяет существующий список свойств доступа к файлам, который используется драйвером #H5FD_ROS3, добавляя или обновляя конечную точку URL списка свойств. Если не указано, драйвер #H5FD_ROS3 использует стандартный s3.<region-code>.amazonaws.com, если только альтернативная конечная точка URL не указана в переменной среды AWS_ENDPOINT_URL_S3 или AWS_ENDPOINT_URL. Имейте в виду: чтобы сначала установить конечную точку, вам необходимо создать правильный список свойств доступа к файлу с помощью H5Pset_fapl_ros3() и использовать этот список в качестве входного argument function H5Pset_fapl_ros3_endpoint().

  Полный список мест, в которых драйвер ищет конечную точку URL, а также способы подавления всех источников, кроме этого, приведены в sec_ros3_endpoint.

  Обратите внимание: конечная точка URL необходима только в том случае, если вы хотите получить доступ к корзине S3 с помощью альтернативного URL. Например, это может быть полезно при использовании URI object s3:// для доступа к файлам, расположенным где-то кроме стандартного s3.<region-code>.amazonaws.com.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_ros3_endpoint

  Цель: изменить список свойств доступа к файлам, добавив или изменив свойство URL-адреса конечной точки.

  с: 2.0.0

  </details>

  **Реализация C:** [H5FDros3.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-934)

  Источник: [H5FDros3.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-924) · [H5FDros3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:48114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48114)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_87232d12a080b40a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L48142)

  H5Pset_fapl_ros3_token() изменяет существующий список свойств доступа к файлам, который используется драйвером #H5FD_ROS3, путем добавления или обновления token сеанса/безопасности списка свойств. Имейте в виду: чтобы сначала установить token, вам необходимо создать правильный список свойств доступа к файлу с помощью H5Pset_fapl_ros() и использовать этот список в качестве входного argument function H5Pset_fapl_ros3_token().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_ros3_token`](../../docs/core_catalog/bindings/document.lm2#L48142):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_ros3_token(input_fapl_id input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: token сеанса необходим только в том случае, если вы хотите получить доступ к корзине S3 с использованием временных учетных данных безопасности.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_ros3_token

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_ROS3, определенный в этом исходном файле, добавив или изменив свойство token сеанса/безопасности.

  с: 1.14.2

  </details>

  **Реализация C:** [H5FDros3.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-778)

  Источник: [H5FDros3.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.c&lang=ru#line-767) · [H5FDros3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDros3.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:48130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5decdc7de1a0573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L42997)

  ------------------------------------------------------------------------- function: H5Pset_fapl_sec2

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_sec2`](../../docs/core_catalog/bindings/document.lm2#L42997):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_sec2(input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_SEC2, определенный в этом исходном файле.  Специальных свойств драйвера нет.

  </details>

  **Реализация C:** [H5FDsec2.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.c&lang=ru#line-219)

  Источник: [H5FDsec2.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.c&lang=ru#line-207) · [H5FDsec2.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsec2.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85f37aa27b00ce41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L50264)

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

  **Форма вызова [`H5Pset_fapl_split`](../../docs/core_catalog/bindings/document.lm2#L50264):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_split(input_fapl input_meta_ext input_meta_plist_id input_raw_ext input_raw_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  fapl — идентификатор списка свойств доступа к файлу.

  meta_ext — это расширение имени файла метаданных. Расширение добавляется к имени, передаваемому в H5FDopen(), обычно из H5Fcreate() или H5Fopen(), для формирования имени файла метаданных. Если в расширении используется string \TText{%%s}, она работает как генератор имен, например H5Pset_fapl_multi().

  meta_plist_id  — это идентификатор списка свойств доступа к файлу для файла метаданных.

  raw_ext — это расширение имени файла необработанных данных. Расширение добавляется к имени, передаваемому в H5FDopen(), обычно из H5Fcreate() или H5Fopen(), для формирования имени файла необработанных данных. Если в расширении используется string \TText{%%s}, она работает как генератор имен, как в H5Pset_fapl_multi(). В string не должно быть других спецификаторов format.

  raw_plist_id — идентификатор списка свойств доступа к файлу для файла необработанных данных.

  Если пользователь желает проверить, используется ли этот драйвер, он должен вызвать H5Pget_driver() и сравнить возвращаемое значение со string #H5FD_MULTI. Положительное совпадение подтвердит, что используется мультидрайвер; HDF5 не предоставляет механизма определения того, был ли он вызван в качестве особого случая, вызванного H5Pset_fapl_split().

  Пример:

  -------------------------------------------------------------------------
  function: H5Pset_fapl_split

  Назначение: function совместимости. Заставляет мульти-драйвер действовать как старый сплит-драйвер, который хранил метаданные в одном файле, а необработанные данные — в другом.

  с: 1.4.0

  </details>

  **Реализация C:** [H5FDmulti.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-206)

  Источник: [H5FDmulti.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.c&lang=ru#line-192) · [H5FDmulti.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDmulti.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:50247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5dfd45641e69d9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53589)

  H5Pset_fapl_splitter() устанавливает идентификатор списка свойств доступа к файлу fapl_id для использования драйвера разделителя.

  **Результат:** \herr_t

  SUCCEED/FAIL
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_splitter`](../../docs/core_catalog/bindings/document.lm2#L53589):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_splitter(input_fapl_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разделитель VFD повторяет манипуляции с файлами (например, создание, усечение) и вызовы записи во второй файл, доступный только для записи.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_splitter

  Назначение: устанавливает список свойств доступа к файлам для использования драйвера разделителя.

  Примечание. Разделитель VFD не следует путать с разделителем VFD, который является упрощением мульти-VFD и создает отдельные файлы для метаданных и данных.

  с: 1.12.1,  обратно портирован на 1.10.7

  </details>

  **Реализация C:** [H5FDsplitter.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=ru#line-260)

  Источник: [H5FDsplitter.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.c&lang=ru#line-250) · [H5FDsplitter.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsplitter.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:53572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53572)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f5e786bafdc5cae1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L43005)

  ------------------------------------------------------------------------- function: H5Pset_fapl_stdio

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_stdio`](../../docs/core_catalog/bindings/document.lm2#L43005):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_stdio(input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_STDIO, определенный в этом исходном файле.  Специальных свойств драйвера нет.

  </details>

  **Реализация C:** [H5FDstdio.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.c&lang=ru#line-267)

  Источник: [H5FDstdio.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.c&lang=ru#line-255) · [H5FDstdio.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDstdio.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfa7150faa909c2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L54384)

  H5Pset_fapl_subfiling() изменяет список свойств доступа к файлам для использования драйвера #H5FD_SUBFILING.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_subfiling`](../../docs/core_catalog/bindings/document.lm2#L54384):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_subfiling(input_fapl_id input_vfd_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйвер #H5FD_SUBFILING — это файловый драйвер на основе MPI, который позволяет приложению HDF5 распределять логический файл HDF5 по коллекции "subfiles" в сегменте данных "stripes" одинакового размера. Ввод-вывод в логический файл HDF5 затем направляется в соответствующий "subfile" в соответствии с
  Конфигурация #H5FD_SUBFILING и система концентраторов ввода-вывода, которые MPI ранжируют рабочие worker thread.

  Предоставляя настраиваемый размер полосы, количество концентраторов ввода-вывода и method выбора MPI в качестве концентраторов ввода-вывода, драйвер #H5FD_SUBFILING призван позволить приложению HDF5 найти золотую середину между подходами с одним общим файлом и подходом «файл-на-процесс» к параллельному файловому вводу-выводу для конкретной машины, на которой работает приложение. В целом, цель состоит в том, чтобы избежать некоторой сложности подхода «файл к процессу», а также минимизировать проблемы блокировки подхода с одним общим файлом в параллельной файловой системе.

  -------------------------------------------------------------------------
  function: H5Pset_fapl_subfiling

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_SUBFILING, определенный в этом исходном файле.  Все свойства, специфичные для драйвера, передаются как pointer на соответствующим образом инициализированный instance H5FD_subfiling_config_t.
  Если NULL передается в качестве structure H5FD_subfiling_config_t, вместо нее будет использоваться structure по умолчанию.

  Примечание. Поскольку драйвер #H5FD_SUBFILING является файловым драйвером на основе MPI, приложение HDF5 должно гарантировать, что H5Pset_mpi_params() вызывается перед этой процедурой, чтобы соответствующий коммуникатор MPI и информационные object были настроены для использования #H5FD_SUBFILING и Драйвера #H5FD_IOC.

  Примечание. Текущая архитектура драйвера #H5FD_SUBFILING требует, чтобы приложение HDF5 было инициализировано с помощью MPI_Init_thread() с использованием значения MPI_THREAD_MULTIPLE для уровня поддержки thread.

  примечание: parameter `vfd_config` может быть NULL. В этом случае будет использоваться эталонная реализация концентратора ввода-вывода VFD с настройками по умолчанию: один концентратор ввода-вывода на узел и размером полосы 32 МБ. Обратитесь к документации H5FD_subfiling_config_t для получения информации о настройке драйвера #H5FD_SUBFILING.

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDsubfiling.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-443)

  Источник: [H5FDsubfiling.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-428) · [H5FDsubfiling.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:54374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_51c4da2d5a1c683a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L43013)

  ------------------------------------------------------------------------- function: H5Pset_fapl_windows

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fapl_windows`](../../docs/core_catalog/bindings/document.lm2#L43013):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fapl_windows(input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Изменить список свойств доступа к файлу, чтобы использовать драйвер H5FD_WINDOWS, определенный в этом исходном файле.  Специальных свойств драйвера нет.

  Примечание. Windows VFD представлял собой просто объединение драйверов SEC2 и STDIO, поэтому он был удален.  Выбор Windows VFD фактически установит SEC2 VFD (, хотя для обратной совместимости мы сохраним символ H5FD_WINDOWS).

  </details>

  **Реализация C:** [H5FDwindows.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.c&lang=ru#line-43)

  Источник: [H5FDwindows.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.c&lang=ru#line-25) · [H5FDwindows.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDwindows.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:42990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42990)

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

- [`document\hdf5\H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L43682)

  1.8.5 function расширена для работы со списками свойств создания групп.

  **Результат:** Успех: true, если доступны все фильтры, false, если один или несколько фильтров в данный момент недоступны.
  Сбой: FAIL при ошибке.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pall_filters_avail`](../../docs/core_catalog/bindings/document.lm2#L43682):**

  ```lm2
  document\hdf5\hdf5\H5Pall_filters_avail(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pall_filters_avail

  Цель: это процедура запроса для проверки того, что все фильтры, установленные в списке свойств создания dataset, доступны в данный момент.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pocpl.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-930)

  Источник: [H5Pocpl.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-917) · [H5Ppublic.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1975) · [Адаптер LMX: document.lm2:43674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43674)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfc9d9864bfd4502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L53252)

  H5Pfill_value_defined() определяет, определено ли значение заполнения в списке свойств создания dataset. `plist.` Допустимые значения, возвращаемые в статусе:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pfill_value_defined`](../../docs/core_catalog/bindings/document.lm2#L53252):**

  ```lm2
  document\hdf5\hdf5\H5Pfill_value_defined(input_plist input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение <table>
  <tr>
  <td>#H5D_FILL_VALUE_UNDEFINED</td>
  <td>Fill не определено. Значение </td>
  </tr>
  <tr>
  <td>#H5D_FILL_VALUE_DEFAULT</td>
  <td>Fill является значением библиотеки по умолчанию. Значение </td>
  </tr>
  <tr>
  <td>#H5D_FILL_VALUE_USER_DEFINED</td>
  <td>Fill определяется приложением. </td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  function: H5Pfill_value_defined

  Цель: Проверить, определено ли значение заполнения.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3384)

  Источник: [H5Pdcpl.c:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3374) · [H5Ppublic.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5887) · [Адаптер LMX: document.lm2:53241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53241)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b423843e91771bb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L53209)

  H5Pget_alloc_time() извлекает время выделения места для хранения необработанных данных dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Настройка времени возвращается в `alloc_time` в виде одного из следующих значений:

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L53209):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alloc_time(input_plist_id input_alloc_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  <table>
  <tr>
  <td>#H5D_ALLOC_TIME_DEFAULT  </td>
  <td>Использует время выделения по умолчанию, основанное на method хранения dataset.  См. описание `alloc_time` в H5Pset_alloc_time(), чтобы узнать время выделения по умолчанию для различных method хранения. </td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_EARLY</td>
  <td>Все пространство выделяется при создании dataset. </td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_INCR</td>
  <td>Пространство выделяется постепенно по мере записи данных в dataset.</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_LATE</td>
  <td>Все пространство выделяется при первой записи данных в dataset.</td>
  </tr>
  </table>

  Примечание. H5Pget_alloc_time() предназначен для совместной работы со свойствами значения заполнения dataset и временем записи значения заполнения, установленными с помощью function H5Pget_fill_value() и H5Pget_fill_time().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3502)

  Источник: [H5Ppublic.h:5920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5920) · [Адаптер LMX: document.lm2:53198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53198) · [H5Ppublic.h:5967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5967) · [Адаптер LMX: document.lm2:53198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce034d0de3d62768).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52799)

  H5Pget_chunk() извлекает размер фрагментов необработанных данных фрагментированного dataset макета. Эта function действительна только для списков свойств создания dataset. В лучшем случае будут инициализированы элементы `max_ndims` из `dim`.

  **Результат:** Возвращает размерность чанка в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_chunk`](../../docs/core_catalog/bindings/document.lm2#L52799):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk(input_plist_id input_max_ndims input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2060)

  Источник: [H5Ppublic.h:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5968) · [Адаптер LMX: document.lm2:52787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52787) · [H5Ppublic.h:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5989) · [Адаптер LMX: document.lm2:52787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_55fd136050832bba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55457)

  H5Pget_chunk_cache() извлекает количество слотов фрагментов в hash table cache фрагментов необработанных данных, максимально возможное количество byte в cache фрагментов необработанных данных и значение политики вытеснения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L55457):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти значения извлекаются из списка свойств доступа к dataset. Если значения не были установлены в списке свойств, то возвращаемые значения будут соответствующими значениями из списка свойств доступа к файлу по умолчанию.

  Любые (или все) argument pointer могут быть null pointer, и в этом случае соответствующие данные не возвращаются.

  с: 1.8.3

  </details>

  **Реализация C:** [H5Pdapl.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-816)

  Источник: [H5Ppublic.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7343) · [Адаптер LMX: document.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55444) · [H5Ppublic.h:7373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7373) · [Адаптер LMX: document.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55444)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_762e75df3d158d30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55752)

  H5Pget_chunk_opts() извлекает настройку параметра реберного фрагмента, хранящуюся в списке свойств создания dataset `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L55752):**

  ```lm2
  document\hdf5\hdf5\H5Pget_chunk_opts(input_plist_id input_opts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2667)

  Источник: [H5Ppublic.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5990) · [Адаптер LMX: document.lm2:55739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55739) · [H5Ppublic.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6015) · [Адаптер LMX: document.lm2:55739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02770b92c5284250).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L57217)

  H5Pget_external() возвращает информацию о внешнем файле. Внешний файл определяется его index `idx`, который представляет собой число от нуля до N-1, где N — значение, возвращаемое функцией H5Pget_external_count(). В array `name` копируется не более символов `name_size`. Если имя внешнего файла длиннее `name_size` с нулевым ограничителем, return value не завершается нулем (аналогично strncpy()).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_external`](../../docs/core_catalog/bindings/document.lm2#L57217):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external(input_plist_id input_idx input_name_size input_name input_offset input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `name_size` равен нулю или `name` является null pointer, имя внешнего файла не возвращается. Если `offset` или `size` являются null pointer, соответствующая информация не возвращается.

  2.0.0 `offset` type parameter изменен на HDoff_t с off_t.
  1.6.4 `idx` type parameter изменен на unsigned.

  Примечание. В 1.14.x и более ранних версиях parameter offset имел type off_t, который представляет собой длинное значение со знаком 32 в Windows, что ограничивало допустимое offset, которое может быть возвращено до 2 GiB.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2833)

  Источник: [H5Ppublic.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6073) · [Адаптер LMX: document.lm2:57197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57197) · [H5Ppublic.h:6110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6110) · [Адаптер LMX: document.lm2:57197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ad5beb765137509).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L43694)

  ------------------------------------------------------------------------- function: H5Pget_external_count

  **Результат:** Успех: количество внешних файлов.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_external_count`](../../docs/core_catalog/bindings/document.lm2#L43694):**

  ```lm2
  document\hdf5\hdf5\H5Pget_external_count(input_plist_id)
  ```

  <a id="worked-capi_1de738d357c04e3b"></a>
  **Пример на LMX · `H5Pget_external_count`**

  Сравним результат `H5Pget_external_count` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := document\hdf5\hdf5\H5Pget_external_count(plist_id)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Возвращает количество внешних файлов для этого dataset.

  </details>

  **Реализация C:** [H5Pdcpl.c:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2788)

  Источник: [H5Pdcpl.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2776) · [H5Ppublic.h:6112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6112) · [Адаптер LMX: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43686)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1de738d357c04e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L53236)

  H5Pget_fill_time() проверяет список свойств создания dataset plist_id, чтобы определить, когда значения заполнения должны быть записаны в dataset. Допустимые значения, возвращаемые в `fill_time`, следующие:

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fill_time`](../../docs/core_catalog/bindings/document.lm2#L53236):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_time(input_plist_id input_fill_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения <table>
  <tr>
  <td>#H5D_FILL_TIME_IFSET</td>
  <td>Fill записываются в dataset, когда пространство для хранения выделяется, только если существует определяемое пользователем значение заполнения, т. е. значение, заданное с помощью H5Pset_fill_value(). (По умолчанию) Значения </td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_ALLOC</td>
  <td>Fill записываются в dataset при выделении места для хранения. Значения </td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_NEVER</td>
  <td>Fill никогда не записываются в dataset.</td>
  </tr>
  </table>

  Примечание: H5Pget_fill_time() предназначен для работы в координации со свойствами значения заполнения dataset и времени выделения dataset, полученными с помощью function H5Pget_fill_value() и H5Pget_alloc_time().type == H5FD_MEM_DRAW

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3582)

  Источник: [H5Ppublic.h:6129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6129) · [Адаптер LMX: document.lm2:53226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53226) · [H5Ppublic.h:6172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6172) · [Адаптер LMX: document.lm2:53226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53226)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be646090f00f23da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L52130)

  value H5Pget_fill_value() возвращает значение заполнения dataset, определенное в списке свойств создания dataset `plist_id.` Значение заполнения возвращается через pointer `value` и преобразуется в datatype, указанный `type_id.`. Этот datatype может отличаться от datatype значения заполнения в списке свойств, но библиотека HDF5 должна иметь возможность конвертировать между ними datatype.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fill_value`](../../docs/core_catalog/bindings/document.lm2#L52130):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fill_value(input_plist_id input_type_id input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение заполнения не определено, т. е. в списке свойств установлено значение NULL, H5Pget_fill_value() вернет ошибку.
  H5Pfill_value_defined() следует использовать для проверки этого условия перед вызовом H5Pget_fill_value().

  memory должна быть выделена вызывающим приложением.

  Примечание. H5Pget_fill_value() предназначен для координации со свойствами времени выделения storage dataset и времени записи значения заполнения, которые можно получить с помощью function H5Pget_alloc_time() и H5Pget_fill_time() соответственно.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3280)

  Источник: [H5Ppublic.h:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6173) · [Адаптер LMX: document.lm2:52117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52117) · [H5Ppublic.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6209) · [Адаптер LMX: document.lm2:52117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52117)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02de394fb483fee3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L57174)

  H5Pget_filter1() возвращает информацию о фильтре, заданном его номером фильтра, в конвейере фильтров, указанном списком свойств, с которым он связан.

  **Результат:** Возвращает идентификатор фильтра в случае успеха;  В противном случае возвращает отрицательное значение. См.: #H5Z_filter_t.

  **Форма вызова [`H5Pget_filter1`](../../docs/core_catalog/bindings/document.lm2#L57174):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter1(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id должен быть списком свойств создания dataset или группы.

  фильтр — это значение от нуля до N-1, как описано в H5Pget_nfilters(). function вернет отрицательное значение, если номер фильтра выходит за пределы диапазона.

  structure argument `flags` обсуждается в H5Pset_filter().

  При вводе `cd_nelmts` указывает количество записей в array cd_values, выделенное вызывающей стороной; при возврате cd_nelmts содержит количество значений, определенных фильтром.

  Если `name` является pointer на array размером не менее `namelen` byte, имя фильтра будет скопировано в этот array. Имя будет завершаться нулем, если `namelen` достаточно большой. Возвращаемым именем фильтра будет имя, указанное в файле, имя, зарегистрированное для фильтра, или пустая string.

  1.8.5 function расширена для работы со списками свойств создания групп.
  Добавлены фильтры 1.8.0 N и фильтры offset масштаба.
  1.8.0 function H5Pget_filter() переименована в H5Pget_filter1() и устарела в этом выпуске.
  1.6.4 `filter` type parameter изменен на unsigned.

  устарела: Когда эта function устарела?

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pocpl.c:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1643)

  Источник: [H5Ppublic.h:10420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10420) · [Адаптер LMX: document.lm2:57153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57153) · [H5Ppublic.h:10475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10475) · [Адаптер LMX: document.lm2:57153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4fc4faf838eab19e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L57148)

  H5Pget_filter2() возвращает информацию о фильтре, указанном его номером фильтра, в конвейере фильтров, указанном в списке свойств, с которым он связан.

  **Результат:** Возвращает отрицательное значение в случае неудачи и идентификатор фильтра в случае успеха (см. #H5Z_filter_t):
  - #H5Z_FILTER_DEFLATE Фильтр сжатия данных, использующий алгоритм gzip.
  - #H5Z_FILTER_SHUFFLE Фильтр перетасовки данных
  - #H5Z_FILTER_FLETCHER32 Фильтр обнаружения ошибок, использующий алгоритм контрольной суммы Fletcher32.
  - #H5Z_FILTER_SZIP Фильтр сжатия данных, использующий алгоритм SZIP.
  - #H5Z_FILTER_NBIT Фильтр сжатия данных, использующий N-битный алгоритм.
  - #H5Z_FILTER_SCALEOFFSET Фильтр сжатия данных, использующий алгоритм offset масштаба.

  **Форма вызова [`H5Pget_filter2`](../../docs/core_catalog/bindings/document.lm2#L57148):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter2(input_plist_id input_idx input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id должен быть списком свойств создания dataset или группы.

  idx — это значение от нуля до N-1, как описано в H5Pget_nfilters(). function вернет отрицательное значение, если номер фильтра выходит за пределы диапазона.

  structure argument `flags` обсуждается в H5Pset_filter().

  При вводе `cd_nelmts` указывает количество записей в array cd_values, выделенное вызывающей стороной; при возврате cd_nelmts содержит количество значений, определенных фильтром.

  Если `name` является pointer на array размером не менее `namelen` byte, имя фильтра будет скопировано в этот array. Имя будет завершаться нулем, если `namelen` достаточно большой. Возвращаемым именем фильтра будет имя, указанное в файле, имя, зарегистрированное для фильтра, или пустая string.

  filter_config — это битовое field, описанное в H5Zget_filter_info().

  1.8.5 Function, расширенное для работы со списками свойств создания групп.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-748)

  Источник: [H5Ppublic.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2075) · [Адаптер LMX: document.lm2:57121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57121) · [H5Ppublic.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2136) · [Адаптер LMX: document.lm2:57121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_db838ca24061b40b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L47746)

  H5Pget_filter_by_id1() возвращает информацию о фильтре, указанную в `id`, идентификаторе фильтра.

  **Результат:** Возвращает неотрицательное значение в случае успеха;  В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_filter_by_id1`](../../docs/core_catalog/bindings/document.lm2#L47746):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id1(input_plist_id input_id input_flags input_cd_nelmts input_cd_values input_namelen input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id должен быть списком свойств создания dataset или группы, а идентификатор должен находиться в связанном конвейере фильтров.

  parameter `id` и `flags` используются таким же образом, как описано при обсуждении H5Pset_filter().

  Помимо того, что они используются для вывода, parameter cd_nelmts и `cd_values`[] используются таким же образом, как описано при обсуждении H5Pset_filter().
  При вводе parameter `cd_nelmts` указывает количество записей в array `cd_values`[], выделенных вызывающей программой; при выходе он содержит количество значений, определенных фильтром.

  При вводе parameter `namelen` указывает количество символов, выделенных для имени фильтра вызывающей программой в array `name`[]. На выходе `name`[] содержит имя фильтра по одному символу имени в каждом элементе array.

  Если фильтр, указанный в `id`, не установлен для списка свойств, будет возвращена ошибка и эта function завершится ошибкой.

  1.8.5 function расширена для работы со списками свойств создания групп.
  1.8.0 function H5Pget_filter_by_id() переименована в H5Pget_filter_by_id1() и устарела в этом выпуске.

  устарела: Начиная с HDF5-1.8 , эта function устарела в пользу H5Pget_filter_by_id2() или макроса H5Pget_filter_by_id().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pocpl.c:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1720)

  Источник: [H5Ppublic.h:10478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10478) · [Адаптер LMX: document.lm2:47727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47727) · [H5Ppublic.h:10532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10532) · [Адаптер LMX: document.lm2:47727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_294fa83d295d95bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L47722)

  H5Pget_filter_by_id2() возвращает информацию о фильтре, указанном в `filter_id`, идентификаторе фильтра.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_filter_by_id2`](../../docs/core_catalog/bindings/document.lm2#L47722):**

  ```lm2
  document\hdf5\hdf5\H5Pget_filter_by_id2(input_plist_id input_filter_id input_flags input_cd_nelmts input_cd_values input_namelen input_name input_filter_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id должен быть списком свойств создания dataset или группы, а `filter_id` должен находиться в связанном конвейере фильтров.

  parameter `filter_id` и `flags` используются таким же образом, как описано при обсуждении H5Pset_filter().

  Помимо того, что они используются для вывода, parameter `cd_nelmts` и `cd_values`[] используются таким же образом, как описано при обсуждении H5Pset_filter(). При вводе parameter `cd_nelmts` указывает количество записей в array `cd_values`[], выделенных вызывающей программой; при выходе он содержит количество значений, определенных фильтром.

  При вводе parameter `namelen` указывает количество символов, выделенных для имени фильтра вызывающей программой в array `name`[]. На выходе `name`[] содержит имя фильтра по одному символу имени в каждом элементе array.

  filter_config — это битовое field, описанное в H5Zget_filter_info().

  Если фильтр, указанный в `filter_id`, не установлен для списка свойств, будет возвращена ошибка и H5Pget_filter_by_id2() завершится ошибкой.

  1.8.5 function расширена для работы со списками свойств создания групп.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-873)

  Источник: [H5Ppublic.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2139) · [Адаптер LMX: document.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47701) · [H5Ppublic.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2194) · [Адаптер LMX: document.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47701)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3607476dd3a0206).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L43586)

  1.10.0 #H5D_VIRTUAL добавлен в этот выпуск.

  **Результат:** Успех: type макета.

  Сбой: H5D_LAYOUT_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_layout`](../../docs/core_catalog/bindings/document.lm2#L43586):**

  ```lm2
  document\hdf5\hdf5\H5Pget_layout(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pget_layout

  Цель: Получает type макета списка свойств создания dataset.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1968)

  Источник: [H5Pdcpl.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1956) · [H5Ppublic.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6210) · [Адаптер LMX: document.lm2:43578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43578)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_560f15d0e02a24bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L43702)

  ------------------------------------------------------------------------- function: H5Pget_nfilters

  **Результат:** Успех: количество фильтров или ноль, если их нет.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_nfilters`](../../docs/core_catalog/bindings/document.lm2#L43702):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nfilters(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает количество фильтров в конвейере данных или ссылок в зависимости от того, является ли PLIST_ID списком свойств создания dataset или создания группы.  В каждом конвейере фильтры пронумерованы от нуля до N-1, где N — значение, возвращаемое этой function.  При выводе в файл фильтры конвейера применяются в порядке возрастания (для ввода — обратное).

  </details>

  **Реализация C:** [H5Pocpl.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-703)

  Источник: [H5Pocpl.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-685) · [H5Ppublic.h:2197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2197) · [Адаптер LMX: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43686)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_79220331d46095d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L55284)

  H5Pget_virtual_count() получает количество сопоставлений для виртуального dataset, список свойств создания которого указан в `dcpl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_count`](../../docs/core_catalog/bindings/document.lm2#L55284):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_count(input_dcpl_id input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \see_virtual

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2322)

  Источник: [H5Ppublic.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6245) · [Адаптер LMX: document.lm2:55274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55274) · [H5Ppublic.h:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6264) · [Адаптер LMX: document.lm2:55274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f1eb96f0da15501).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L56358)

  H5Pget_virtual_dsetname() принимает список свойств создания dataset для виртуального dataset, `dcpl_id`, index сопоставления, index, размер имени dataset для исходного dataset, размер и извлекает имя исходного dataset, используемого при сопоставлении.

  **Результат:** Возвращает длину имени dataset в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_dsetname`](../../docs/core_catalog/bindings/document.lm2#L56358):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_dsetname(input_dcpl_id input_index input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В имени возвращается до `size` символов имени dataset; дополнительные символы, если таковые имеются, не возвращаются пользовательскому приложению.

  \details_namelen{dataset,H5Pget_virtual_dsetname}

  \see_virtual

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2573)

  Источник: [H5Ppublic.h:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6265) · [Адаптер LMX: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56341) · [H5Ppublic.h:6300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6300) · [Адаптер LMX: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4fcce685634f382a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L56372)

  H5Pget_virtual_filename() принимает список свойств создания dataset для виртуального dataset, `dcpl_id`, index сопоставления, index, размер имени файла для исходного dataset, размер и извлекает имя файла для исходного dataset, используемого при сопоставлении.

  **Результат:** Возвращает длину имени файла в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_filename`](../../docs/core_catalog/bindings/document.lm2#L56372):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_filename(input_dcpl_id input_index input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В имени файла возвращается до `size` символов; дополнительные символы, если таковые имеются, не возвращаются пользовательскому приложению.

  \details_namelen{файл,H5Pget_virtual_filename}

  \see_virtual

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2516)

  Источник: [H5Ppublic.h:6301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6301) · [Адаптер LMX: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56341) · [H5Ppublic.h:6337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6337) · [Адаптер LMX: document.lm2:56341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dbd4476ee1273b55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L54168)

  H5Pget_virtual_prefix() извлекает префикс, примененный к пути всех пройденных исходных файлов VDS.

  **Результат:** В случае успеха возвращает неотрицательное значение, указывающее размер префикса в byte без терминатора NULL; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L54168):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_prefix(input_dapl_id input_prefix input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При прохождении исходного файла VDS префикс извлекается из списка свойств доступа к dataset `dapl_id`, возвращается в выделенном пользователем buffer, на который указывает `prefix`, и добавляется к имени файла, хранящемуся в виртуальном файле VDS, заданном с помощью H5Pset_virtual().

  Размер префикса в byte, включая терминатор NULL, указывается в `size.`. Если `size` неизвестен, предварительный вызов H5Pget_virtual_prefix() с pointer `prefix`, установленным в NULL, вернет размер префикса без Терминатор NULL.

  \see_virtual

  с: 1.10.2

  </details>

  **Реализация C:** [H5Pdapl.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1522)

  Источник: [H5Ppublic.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7415) · [Адаптер LMX: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54143) · [H5Ppublic.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7448) · [Адаптер LMX: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2226dcec307636c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54628)

  H5Pget_virtual_printf_gap() возвращает максимальное количество отсутствующих файлов и/или dataset в стиле printf для определения размера неограниченного виртуального dataset `gap_size` с использованием списка свойств доступа для виртуального dataset `dapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L54628):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значением библиотеки по умолчанию для `gap_size` является 0 (ноль).

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1255)

  Источник: [H5Ppublic.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7449) · [Адаптер LMX: document.lm2:54616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54616) · [H5Ppublic.h:7474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7474) · [Адаптер LMX: document.lm2:54616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8840ee1a0ac095c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54914)

  H5Pget_virtual_spatial_tree() извлекает настройку flag <i>use пространственного дерева</i> для списка свойств создания dataset `dcpl_id.`. Этот параметр определяет, будет ли dataset, созданный с помощью списка свойств создания dataset `dcpl_id`, строить пространственное дерево и использовать его в попытке оптимизировать определенные операции. Значение параметра возвращается в виде boolean pointer use_tree.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L54914):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование пространственного дерева ускорит процесс поиска по сопоставлениям для определения тех, которые содержат пересечения с выбранной пользователем областью.
  Если дерево отключено, все сопоставления будут просто перебираться и проверяться напрямую.

  В некоторых рабочих процессах затраты на создание дерева могут перевешивать время, сэкономленное на чтении. В этом случае отключение этого свойства приведет к повышению производительности, хотя ожидается, что почти во всех случаях использование дерева в сети принесет пользу.

  -----------------------------------------------------------------------------
  function: H5Pget_virtual_spatial_tree

  Цель:

  Получите доступ к flag, указывающему, создают ли dataset, созданные данным dcpl, пространственное дерево, и используйте его при поиске по сопоставлениям VDS.

  Использование пространственного дерева ускорит процесс поиска по сопоставлениям для определения тех, которые содержат пересечения с выбранной пользователем областью.
  Если дерево отключено, все сопоставления будут просто перебираться и проверяться напрямую.

  В некоторых рабочих процессах затраты на создание дерева могут перевешивать время, сэкономленное на чтении. В этом случае отключение этого свойства приведет к повышению производительности, хотя ожидается, что почти во всех случаях использование дерева в сети принесет пользу.

  с: 2.0.0

  </details>

  **Реализация C:** [H5Pdapl.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1584)

  Источник: [H5Pdapl.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1559) · [H5Ppublic.h:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6039) · [Адаптер LMX: document.lm2:54901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4832d7e065e065f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L56024)

  H5Pget_virtual_srcspace() принимает список свойств создания dataset для виртуального dataset `dcpl_id` и index сопоставления `index` и возвращает идентификатор dataspace для выбора в исходном dataset, используемом при сопоставлении.

  **Результат:** \hid_t{действительный идентификатор dataspace}

  Возвращает идентификатор dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_srcspace`](../../docs/core_catalog/bindings/document.lm2#L56024):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_srcspace(input_dcpl_id input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \see_virtual

  -------------------------------------------------------------------------
  function: H5Pget_virtual_srcspace

  Цель: принимает список свойств создания dataset для виртуального dataset dcpl_id и index сопоставления index и возвращает идентификатор dataspace для выбора в исходном dataset, используемом при сопоставлении.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2416)

  Источник: [H5Pdcpl.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2402) · [H5Ppublic.h:6338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6338) · [Адаптер LMX: document.lm2:56011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4b4032130a1b330).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L53330)

  dapl_id

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L53330):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_view(input_dapl_id input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \dapl_id
  H5Pget_virtual_view()  принимает список свойств доступа к виртуальному dataset `dapl_id` и извлекает flag `view`, установленный вызовом H5Pset_virtual_view().

  \see_virtual

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1114)

  Источник: [H5Ppublic.h:7475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7475) · [Адаптер LMX: document.lm2:53321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53321) · [H5Ppublic.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7495) · [Адаптер LMX: document.lm2:53321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53321)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8dd681922ce78915).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L56036)

  H5Pget_virtual_vspace() принимает список свойств создания dataset для виртуального dataset `dcpl_id` и index сопоставления `index` и возвращает идентификатор dataspace для выбора в виртуальном dataset, используемом при сопоставлении.

  **Результат:** \hid_t{действительный идентификатор dataspace}

  Возвращает идентификатор dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_virtual_vspace`](../../docs/core_catalog/bindings/document.lm2#L56036):**

  ```lm2
  document\hdf5\hdf5\H5Pget_virtual_vspace(input_dcpl_id input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \see_virtual

  -------------------------------------------------------------------------
  function: H5Pget_virtual_vspace

  Цель: принимает список свойств создания dataset для виртуального dataset dcpl_id и index сопоставления index и возвращает идентификатор dataspace для выбора в виртуальном dataset, используемом при сопоставлении.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2363)

  Источник: [H5Pdcpl.c:2349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2349) · [H5Ppublic.h:6363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6363) · [Адаптер LMX: document.lm2:56011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56011)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_96e268233d36a46a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L47767)

  H5Pmodify_filter() изменяет указанный `filter` в конвейере фильтра. `plist_id` должен быть списком свойств создания dataset или группы.

  **Результат:** \herr_t

  **Форма вызова [`H5Pmodify_filter`](../../docs/core_catalog/bindings/document.lm2#L47767):**

  ```lm2
  document\hdf5\hdf5\H5Pmodify_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `filter`, `flags` `cd_nelmts`[],  и `cd_values` используются таким же образом и принимают те же значения, что описаны в обсуждении function H5Pset_filter().

  1.8.5 Function, расширенной для работы со списками свойств создания групп.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pocpl.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-537)

  Источник: [H5Ppublic.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2254) · [Адаптер LMX: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47751) · [H5Ppublic.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2281) · [Адаптер LMX: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1701c90f80f656d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L47696)

  H5Premove_filter() удаляет указанный `filter` из конвейера фильтра в списке свойств создания dataset или группы `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Premove_filter`](../../docs/core_catalog/bindings/document.lm2#L47696):**

  ```lm2
  document\hdf5\hdf5\H5Premove_filter(input_plist_id input_filter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `filter` указывает фильтр, который необходимо удалить.
  Допустимые значения для использования в `filter`:

  <table>
  <tr>
  <td>#H5Z_FILTER_ALL</td>
  <td>Удаляет все фильтры из конвейера фильтров</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_DEFLATE</td>
  <td>Фильтр сжатия данных с использованием алгоритма gzip</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SHUFFLE</td>
  <td>Фильтр перетасовки данных</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_FLETCHER32</td>
  <td>Error фильтр обнаружения, использующий алгоритм контрольной суммы Fletcher32</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SZIP</td>
  <td>Фильтр сжатия данных, использующий алгоритм SZIP</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_NBIT</td>
  <td>Фильтр сжатия данных, использующий N-битный алгоритм</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SCALEOFFSET</td>
  <td>Сжатие данных фильтр, использующий алгоритм offset масштаба</td>
  </tr>
  </table>

  Кроме того, пользовательские фильтры можно удалить с помощью этой процедуры, передав идентификатор фильтра, под которым они были зарегистрированы в библиотеке HDF5.

  Попытка удалить фильтр, которого нет в конвейере фильтров, является ошибкой.

  1.8.5 function расширена для работы со списками свойств создания групп.

  -------------------------------------------------------------------------
  function: H5Premove_filter

  Цель: Удаляет фильтр из списка свойств создания dataset; удаляет все фильтры, если FILTER равен H5Z_FILTER_ALL

  с: 1.6.3

  </details>

  **Реализация C:** [H5Pocpl.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-997)

  Источник: [H5Pocpl.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-986) · [H5Ppublic.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2283) · [Адаптер LMX: document.lm2:47685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47685)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dfc9f9ddf8bb5cab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L46713)

  H5Pset_alloc_time() устанавливает время выделения места для хранения необработанных данных dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Время указывается в `alloc_time` с одним из следующих значений:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_alloc_time`](../../docs/core_catalog/bindings/document.lm2#L46713):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alloc_time(input_plist_id input_alloc_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  <table>
  <tr>
  <td>#H5D_ALLOC_TIME_DEFAULT</td>
  <td>Выделить пространство для хранения dataset в момент по умолчанию (Значения по умолчанию различаются в зависимости от method хранения.)</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_EARLY</td>
  <td>Выделить все пространство при создании dataset (по умолчанию для компактных dataset.)</td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_INCR</td>
  <td>Выделить пространство постепенно, как данные записываются в dataset (по умолчанию для фрагментированных dataset).

  Фрагментированные dataset: выделение дискового пространства для каждого фрагмента откладывается до тех пор, пока данные не будут записаны в этот фрагмент.
  Непрерывные dataset: дополнительное выделение пространства для хранения смежных данных рассматривается как позднее выделение.
  Компактные dataset. Для компактных dataset добавочное распределение не допускается; H5Pset_alloc_time() вернет ошибку. </td>
  </tr>
  <tr>
  <td>#H5D_ALLOC_TIME_LATE</td>
  <td> Выделить все пространство при первой записи данных в dataset (по умолчанию для смежных dataset.) </td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  function: H5Pset_alloc_time

  Цель: установить время выделения пространства для dataset во время создания.
  Допустимые значения: H5D_ALLOC_TIME_DEFAULT, H5D_ALLOC_TIME_EARLY,
  H5D_ALLOC_TIME_LATE, H5D_ALLOC_TIME_INCR.

  Примечание. H5Pset_alloc_time() предназначен для совместной работы со свойствами значения заполнения dataset и временем записи значения заполнения, установленными с помощью function H5Pset_fill_value() и H5Pset_fill_time().

  Примечание. Дополнительные перекрестные ссылки см. в H5Dcreate().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3417)

  Источник: [H5Pdcpl.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3405) · [H5Ppublic.h:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6388) · [Адаптер LMX: document.lm2:46701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46701)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ccefdad4d7b8937e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52746)

  H5Pset_chunk() устанавливает размер фрагментов, используемых для хранения фрагментированного dataset макета. Эта function действительна только для списков свойств создания dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_chunk`](../../docs/core_catalog/bindings/document.lm2#L52746):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk(input_plist_id input_ndims input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `ndims` в настоящее время должен иметь тот же размер, что и ранг dataset.

  Значения array `dim` определяют размер фрагментов для хранения необработанных данных dataset. Единицей измерения значений `dim` являются элементы dataset.

  В качестве побочного эффекта этой function макет dataset изменяется на #H5D_CHUNKED, если он еще не установлен.

  Примечание. Размер фрагмента не может превышать размер dataset фиксированного размера. Например, dataset, состоящий из array фиксированного размера 5x4, не может быть определен с помощью фрагментов 10x10.

  Примечание. В версии HDF5 2.0.0,  теперь поддерживается создание dataset с фрагментами размером более 4 GiB. Однако это обновит format файла и не позволит более ранним версиям библиотеки открыть dataset.

  Пользователи также должны знать, что для некоторых операций потребуется перенести весь фрагмент в memory, например, когда установлено значение заполнения или фильтр данных. Эти операции не будут работать в битовых системах 32 при использовании фрагментов размером >= 4 GiB. format файла будет обновлен, когда размер нефильтрованного фрагмента превысит 2<sup>32</sup>-1
  , что равно 4,294,967,295. . Если фильтр увеличивает фрагмент ниже этого значения до уровня выше него, запись может завершиться неудачей, поскольку format файла не был обновлен автоматически.

  Чтобы исправить это, пользователи могут вызвать H5Pset_libver_bounds() с #H5F_LIBVER_V200 в качестве нижней границы. В новом format файлы размеры блоков теперь ограничены 2<sup>64</sup>-1.

  см.: H5Pset_layout(), H5Dwrite().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2006)

  Источник: [H5Ppublic.h:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6446) · [Адаптер LMX: document.lm2:52734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52734) · [H5Ppublic.h:6495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6495) · [Адаптер LMX: document.lm2:52734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_445236f296ebe132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L56445)

  H5Pset_chunk_cache() устанавливает количество элементов, общее количество byte и значение политики вытеснения в cache фрагментов необработанных данных в списке свойств доступа к dataset. После вызова этой function значения, установленные в списке свойств, переопределят значения в списке свойств доступа к файлу.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L56445):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_cache(input_dapl_id input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cache фрагментов необработанных данных вставляет фрагменты в cache, сначала вычисляя хэш-значение, используя адрес фрагмента, а затем используя это хеш-значение в качестве index фрагмента в таблице кэшированных фрагментов. Размер этой hash table, т. е. и количество возможных значений хеш-function, определяется parameter rdcc_nslots. Если другой фрагмент в cache имеет такое же значение хеш-function, это вызывает коллизию, что снижает эффективность. Если вставка фрагмента в cache приведет к тому, что cache станет слишком большим, cache обрезается в соответствии с parameter `rdcc_w0`.

  Мотивация: H5Pset_chunk_cache() используется для настройки parameter cache фрагментов для каждого dataset, в отличие от глобальной настройки файла с помощью H5Pset_cache(). Оптимальные parameter cache фрагментов могут сильно различаться в зависимости от структуры данных и шаблонов доступа, поэтому для оптимальной производительности их необходимо устанавливать индивидуально для каждого dataset. Также может быть полезно уменьшить размер cache фрагментов для dataset, производительность которых не важна, чтобы сэкономить место в memory.

  Пример `Usage`: Следующий код устанавливает cache фрагментов для использования hash table с элементами 12421 и максимальным размером 16 MiB, при этом используется политика вытеснения, указанная для всего файла:
  { H5Pset_chunk_cache(dapl_id, 12421, 16*1024*1024,
  H5D_CHUNK_CACHE_W0_DEFAULT);}

  Использование `Notes`: Размер cache фрагментов является свойством для доступа к dataset и не хранится вместе с dataset или файлом. Чтобы гарантировать одинаковые настройки cache фрагментов при каждом открытии dataset, вызовите H5Dopen() со списком свойств доступа к dataset, где размер cache фрагментов задается путем вызова H5Pset_chunk_cache() для этого списка свойств. Список свойств можно использовать для множественного доступа в одном приложении.

  Для файлов, в которых один и тот же размер cache фрагментов подходит для всех или большинства dataset, можно вызвать H5Pset_cache() со списком свойств доступа к файлу, чтобы установить размер cache фрагментов для доступа ко всем dataset в файле.

  Оба method можно использовать в комбинации, и в этом случае будет применяться размер cache фрагментов, установленный H5Pset_cache(), за исключением определенных dataset, где H5Dopen() вызывается со списком свойств dataset с размером cache фрагментов, установленным H5Pset_chunk_cache().

  При отсутствии каких-либо настроек cache H5Dopen() по умолчанию создаст cache фрагментов 8 MiB для открытого dataset. Если этот размер окажется подходящим, для установки размера cache фрагментов не потребуется вызова какой-либо function.

  Также возможно, что изменение шаблона доступа для последующего доступа к dataset приведет к изменению соответствующего размера cache фрагментов.

  -------------------------------------------------------------------------
  function: H5Pset_chunk_cache

  Цель: установить количество object в cache метаданных и максимальное количество фрагментов и byte в cache фрагментов необработанных данных.
  После установки эти значения переопределят значения в списке свойств доступа к файлу.  Каждое из этих значений можно индивидуально отключить (или не установить вообще), передав макрос:
  H5D_CHUNK_CACHE_NCHUNKS_DEFAULT,
  H5D_CHUNK_CACHE_NSLOTS_DEFAULT,  и/или H5D_CHUNK_CACHE_W0_DEFAULT в зависимости от ситуации.

  Значение RDCC_W0 должно находиться в диапазоне от 0 до 1 включительно и указывает, сколько фрагментов, которые были полностью прочитаны или полностью записаны, отдаются предпочтением для вытеснения.  Значение 0 означает, что полностью прочитанные или записанные фрагменты обрабатываются так же, как и другие фрагменты (вытеснение строго LRU), а значение единицы означает, что полностью прочитанные фрагменты всегда вытесняются раньше других фрагментов.

  с: 1.8.3

  </details>

  **Реализация C:** [H5Pdapl.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-771)

  Источник: [H5Pdapl.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-746) · [H5Ppublic.h:7572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7572) · [Адаптер LMX: document.lm2:56414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc08e2e98a73a54c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56830)

  #H5D_CHUNK_DONT_FILTER_PARTIAL_CHUNKS Если этот параметр включен, фильтры не применяются к частям частичных ребер. Если этот параметр отключен, частичные фрагменты ребер фильтруются. Включение этой опции повысит производительность при добавлении к dataset и, при использовании фильтров сжатия, предотвратит перераспределение этих фрагментов. dataset, созданные с включенной этой опцией, будут недоступны в версиях библиотеки HDF5 до выпуска 1.10. По умолчанию: `Disabled` 0 (zero) Отключает опцию; частичные фрагменты ребер будут сжаты.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_chunk_opts`](../../docs/core_catalog/bindings/document.lm2#L56830):**

  ```lm2
  document\hdf5\hdf5\H5Pset_chunk_opts(input_plist_id input_opts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_chunk_opts() устанавливает parameter реберного фрагмента в списке свойств создания dataset `dcpl_id.`

  Доступная опция подробно описана в разделе parameter.
  Эта опция влияет только на фрагменты, которые не полностью заполнены dataspace dataset. Такие фрагменты называются частичными реберными фрагментами.

  Мотивация: H5Pset_chunk_opts() используется для указания вариантов хранения фрагментов на границе dataspace dataset. Эта возможность позволяет пользователю настраивать производительность в тех случаях, когда размер dataset не может быть кратным размеру фрагмента, а обработка частичных краевых фрагментов может повлиять на производительность.

  -------------------------------------------------------------------------
  function: H5Pset_chunk_opts

  Назначение: устанавливает parameter, связанные с фрагментированным storage dataset.
  storage уже должно быть настроено на фрагментирование.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2615)

  Источник: [H5Pdcpl.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2604) · [H5Ppublic.h:6496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6496) · [Адаптер LMX: document.lm2:56817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56817)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_72049c3208f9d210).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56797)

  H5Pset_deflate() устанавливает method сжатия Deflate и уровень сжатия `level` для списка свойств создания dataset или группы, `plist_id.`.

  **Результат:** \herr_t

  \par_compr_note

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_deflate`](../../docs/core_catalog/bindings/document.lm2#L56797):**

  ```lm2
  document\hdf5\hdf5\H5Pset_deflate(input_plist_id input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор фильтра, установленный в списке свойств:
  #H5Z_FILTER_DEFLATE.

  Уровень сжатия `level` — значение от нуля до девяти включительно. Уровень сжатия 0 (ноль) указывает на отсутствие сжатия; сжатие улучшается, но скорость постепенно снижается от уровней 1 до 9:

  <table>
  <tr>
  <th>Уровень сжатия</th>
  <th>Gzip Action</th>
  </tr>
  <tr>
  <td>0</td>
  <td>Без сжатия</td>
  </tr>
  <tr>
  <td>1</td>
  <td>Лучшая скорость сжатия; наименьшее сжатие от </td>
  </tr>
  <tr>
  <td>2  до 8</td>
  <td>Сжатие улучшается; скорость снижается</td>
  </tr>
  <tr>
  <td>9</td>
  <td>Лучшая степень сжатия; самая медленная скорость</td>
  </tr>
  </table>

  Обратите внимание, что установка уровня сжатия 0 (ноль) не отключает использование фильтра gzip; он просто устанавливает фильтр так, чтобы он не выполнял сжатие при обработке данных.

  Для этого сжатия HDF5 использует GNU gzip.

  1.8.5 function расширена для работы со списками свойств создания групп.

  -------------------------------------------------------------------------
  function: H5Pset_deflate

  Цель: устанавливает method сжатия для конвейера фильтра dataset или групповых ссылок (в зависимости от того, является ли PLIST_ID списком свойств создания dataset или создания группы) на H5Z_FILTER_DEFLATE, а уровень сжатия на LEVEL, который должен иметь значение от нуля до девяти включительно.  Более низкие уровни сжатия работают быстрее, но приводят к меньшему сжатию.  Это тот же алгоритм, который используется программой gzip GNU.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pocpl.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1044)

  Источник: [H5Pocpl.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1028) · [H5Ppublic.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2437) · [Адаптер LMX: document.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bf5fd97f5dea898c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L49158)

  Первый вызов H5Pset_external() устанавливает свойство внешнего storage в списке свойств, тем самым обозначая, что dataset будет храниться в одном или нескольких файлах, отличных от HDF5, внешних по отношению к файлу HDF5. Этот вызов также добавляет имя файла в качестве первого файла в списке внешних файлов. Последующие вызовы function добавляют указанный файл в качестве следующего файла в списке.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_external`](../../docs/core_catalog/bindings/document.lm2#L49158):**

  ```lm2
  document\hdf5\hdf5\H5Pset_external(input_plist_id input_name input_offset input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если dataset разделен на несколько файлов, файлы следует определять по порядку. Общий размер dataset представляет собой сумму argument `size` для всех внешних файлов.
  Если общий размер превышает размер dataset, dataset можно расширить (при условии, что dataspace также позволяет расширение).

  argument `size` указывает количество byte, зарезервированных для данных во внешнем файле. Если для `size` установлено значение
  #H5F_UNLIMITED, внешний файл может иметь неограниченный размер, и в список внешних файлов больше нельзя добавить файлы.
  Если для `size` установлено значение 0 (ноль), внешний файл фактически не будет создан.

  Все внешние файлы для данного dataset должны быть указаны с помощью H5Pset_external() до вызова H5Dcreate() для создания dataset. Если один из этих файлов не существует в системе, когда вызывается H5Dwrite() для записи в него данных, библиотека создаст файл.

  2.0.0 `offset` type parameter изменен на HDoff_t с off_t.

  -------------------------------------------------------------------------
  function: H5Pset_external

  Цель: Добавляет внешний файл в список внешних файлов. PLIST_ID должен быть object ID для списка свойств создания dataset.
  NAME — это имя внешнего файла, OFFSET — это место, где данные начинаются в этом файле, а SIZE — это количество byte, зарезервированных в файле для данных.

  Если dataset разделен на несколько файлов, файлы следует определять по порядку. Общий размер dataset представляет собой сумму argument SIZE для всех внешних файлов.  Если общий размер превышает размер dataset, dataset можно расширить (при условии, что dataspace также допускает расширение).

  Примечание. В 1.14.x и более ранних версиях parameter offset имел type off_t, который представляет собой длинное значение со знаком 32 в Windows, что ограничивало допустимое offset, которое можно установить, равным 2 GiB.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2718)

  Источник: [H5Pdcpl.c:2697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2697) · [H5Ppublic.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6594) · [Адаптер LMX: document.lm2:49140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49140)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_069fa8b347fc57c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L46729)

  H5Pset_fill_time() устанавливает время записи значений заполнения в dataset. Это свойство задается в списке свойств создания dataset `plist_id.`. Время указывается в `fill_time` с одним из следующих значений:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fill_time`](../../docs/core_catalog/bindings/document.lm2#L46729):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_time(input_plist_id input_fill_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  <table>
  <tr>
  <td>#H5D_FILL_TIME_IFSET</td>
  <td>Запись значений заполнения в dataset при выделении места для хранения только в том случае, если существует определяемое пользователем значение заполнения, т. е. значение, заданное с помощью H5Pset_fill_value(). (По умолчанию)</td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_ALLOC</td>
  <td>Запись значений заполнения в dataset при выделении места для хранения.</td>
  </tr>
  <tr>
  <td>#H5D_FILL_TIME_NEVER</td>
  <td>Никогда не записывайте значения заполнения в dataset.</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  function: H5Pset_fill_time

  Цель: установить время записи значения заполнения для dataset.  Допустимые значения: H5D_FILL_TIME_ALLOC и H5D_FILL_TIME_NEVER.

  Примечание: H5Pset_fill_time() предназначен для координации со свойствами значения заполнения dataset и времени выделения dataset, заданными function H5Pset_fill_value() и H5Pset_alloc_time().
  Дополнительные перекрестные ссылки см. в H5Dcreate().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3540)

  Источник: [H5Pdcpl.c:3529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3529) · [H5Ppublic.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6645) · [Адаптер LMX: document.lm2:46718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4e3a64e27d555c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51856)

  H5Pset_fill_value() устанавливает значение заполнения для dataset в списке свойств создания dataset. `value` интерпретируется как datatype `type_id.`. Этот datatype может отличаться от datatype dataset, но библиотека HDF5 должна иметь возможность преобразовывать `value` в datatype dataset при создании dataset.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fill_value`](../../docs/core_catalog/bindings/document.lm2#L51856):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fill_value(input_plist_id input_type_id input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение заполнения по умолчанию — 0 (ноль), которое интерпретируется в соответствии с фактическим datatype dataset.

  Установка `value` в NULL указывает, что значение заполнения должно быть неопределенным.

  -------------------------------------------------------------------------
  function: H5Pset_fill_value

  Цель: установить значение заполнения для списка свойств создания dataset. VALUE интерпретируется как type TYPE, который не обязательно должен быть того же type, что и dataset, но библиотека должна иметь возможность преобразовывать VALUE в type dataset при создании dataset.  Если VALUE равен NULL, это будет интерпретироваться как неопределенное значение заполнения.

  Примечание. Иногда приложения записывают данные только в части выделенного dataset. В таких случаях часто бывает полезно заполнить неиспользуемое пространство известным значением заполнения. Эта function позволяет пользовательскому приложению устанавливать это значение заполнения; function H5Dfill() и H5Pset_fill_time() соответственно предоставляют возможность применить значение заполнения по требованию или настроить его автоматическое применение.

  Примечание. Значение заполнения должно быть определено так, чтобы оно подходило для приложения. Хотя значением заполнения по умолчанию для HDF5 является 0 (ноль), часто бывает целесообразно использовать другое значение. Например, может быть полезно использовать значение, которое, как известно, невозможно законно сгенерировать приложению.

  Примечание: H5Pset_fill_value() предназначен для совместной работы с H5Pset_alloc_time() и H5Pset_fill_time(). H5Pset_alloc_time()
   и H5Pset_fill_time(), которые определяют время выделения памяти dataset и операции записи значений заполнения и могут быть важны при настройке производительности приложения.

  Примечание. Дополнительные перекрестные ссылки см. в H5Dcreate().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3096)

  Источник: [H5Pdcpl.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3081) · [H5Ppublic.h:6687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6687) · [Адаптер LMX: document.lm2:51843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51843)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec0ec699f864c6a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L47779)

  H5Pset_filter() добавляет указанный идентификатор `filter` и соответствующие свойства в конец конвейера выходного фильтра.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_filter`](../../docs/core_catalog/bindings/document.lm2#L47779):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter(input_plist_id input_filter input_flags input_cd_nelmts input_cd_values)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id должен быть либо списком свойств создания dataset, либо идентификатором списка свойств создания группы. Если `plist_id` — идентификатор списка свойств создания dataset, фильтр добавляется в конвейер фильтра необработанных данных.

  Если `plist_id` — идентификатор списка свойств создания группы, фильтр добавляется в конвейер фильтра ссылок, который фильтрует фрактальную heap, используемую для хранения большей части метаданных ссылок в группах определенных type. Единственные предопределенные фильтры, которые можно установить в списке свойств создания группы, — это фильтр gzip (#H5Z_FILTER_DEFLATE) и фильтр обнаружения ошибок Fletcher32 (#H5Z_FILTER_FLETCHER32).

  array `cd_values` содержит unsigned integer `cd_nelmts`, которые являются вспомогательными данными для фильтра. Значения обычно используются в качестве parameter для управления фильтром. В method фильтра set_local (вызываемом из `H5Dcreate`) значения интерпретируются и, возможно, изменяются, прежде чем они будут использованы для управления фильтром. Эти, возможно, измененные значения затем сохраняются в заголовке object dataset в качестве вспомогательных данных для фильтра.

  argument `flags` представляет собой битовый вектор со следующими field, определяющими определенные общие свойства фильтра:

  <table>
  <tr>
  <td>#H5Z_FLAG_OPTIONAL</td>
  <td>Если этот bit установлен, фильтр не является обязательным. Если фильтр дает сбой (см. ниже) во время операции H5Dwrite(), то фильтр просто исключается из конвейера для фрагмента, для которого произошел сбой; фильтр не будет участвовать в конвейере во время H5Dread() фрагмента. Это обычно используется для фильтров сжатия:
  если результат фильтра будет больше, чем входные данные, то фильтр сжатия возвращает ошибку, и несжатые данные сохраняются в файле.
  Этот flag не следует устанавливать для фильтра контрольной суммы Fletcher32, поскольку он будет обходить фильтр контрольной суммы, не сообщая приложению об ошибках контрольной суммы. </td>
  </tr>
  <tr>
  <td>#H5Z_FLAG_MANDATORY</td>
  <td>Если фильтр обязателен, то есть установлен как обязательный,
  и фильтр терпит неудачу, поведение библиотеки зависит от того, используется ли cache фрагментов:
  Если cache фрагментов включен, фрагменты данных будут сброшены в файл во время H5Dclose(), и библиотека вернет ошибку в H5Dclose().
  Когда cache фрагментов отключен или недостаточно велик, или чанк удаляется из cache, во время H5Dwrite() произойдет сбой.

  В каждом случае библиотека по-прежнему будет записывать в файл все фрагменты данных, которые были обработаны фильтром до возникновения сбоя.
  Например, предположим, что приложение создает dataset из четырех фрагментов, cache фрагментов включен и достаточно велик, чтобы хранить все четыре фрагмента, а фильтр терпит неудачу при попытке записать четвертый фрагмент. Фактическая очистка кусков произойдет во время H5Dclose(), а не H5Dwrite(). К моменту сбоя H5Dclose() в файл будут записаны первые три фрагмента. Даже если H5Dclose() завершится неудачно, все ресурсы будут освобождены, и файл можно будет правильно закрыть.
  Однако если фильтр не сработает на втором фрагменте, в файл будет записан только первый фрагмент, поскольку после сбоя фильтра ничего больше записать невозможно. </td>
  </tr>
  </table>
  parameter `filter` указывает фильтр, который необходимо установить. Допустимые предопределенные идентификаторы фильтров:

  <table>
  <tr>
  <td>#H5Z_FILTER_DEFLATE</td>
  <td>Фильтр сжатия данных с использованием алгоритма gzip</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SHUFFLE</td>
  <td>Фильтр перетасовки данных</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_FLETCHER32</td>
  <td>Фильтр обнаружения ошибок с использованием контрольной суммы Fletcher32 алгоритм</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SZIP</td>
  <td>Фильтр сжатия данных с использованием алгоритма SZIP</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_NBIT</td>
  <td>Фильтр сжатия данных с использованием N-битного алгоритма</td>
  </tr>
  <tr>
  <td>#H5Z_FILTER_SCALEOFFSET</td>
  <td>Фильтр сжатия данных с использованием offset масштаба Алгоритм</td>
  </tr>
  </table>
  Также см. H5Pset_edc_check() и H5Pset_filter_callback().

  1.8.5 Function, применяемые к спискам свойств создания групп.

  Примечание. Если непустой конвейер фильтров используется со списком свойств создания группы, группа будет создана с новым format файла группы. Фильтры вступят в силу только при использовании плотного storage (см. H5Pset_link_phase_change()) и будут применены к фрактальной heap группы. Фрактальная heap будет содержать большую часть метаданных ссылок группы, включая имена ссылок.

  Примечание. При работе со списками свойств создания групп, если вы
  Добавляя фильтр, которого нет в наборе предопределенных фильтров HDF5, т. е. определяемый пользователем или сторонний фильтр, вы должны сначала определить, будет ли фильтр работать для группы. См. обсуждение set local и возможности применения callback в H5Zregister().

  Примечание. Если для списка свойств установлено несколько фильтров, они будут применяться к каждому фрагменту необработанных данных для dataset или к каждому блоку фрактальной heap для групп в том порядке, в котором они были установлены.

  Примечание. Фильтры можно применять только к фрагментированным dataset; их нельзя использовать с другими method хранения dataset, такими как непрерывные, компактные или внешние dataset.

  Примечание. Элементы dataset переменной длины и справочные datatype области dataset хранятся в отдельных structure файла, называемых heap. В настоящее время к этим heap нельзя применить фильтры.

  примечание: Поведение фильтра в HDF5:
  Фильтры можно вставить в конвейер HDF5 для выполнения
  такие function, как сжатие и преобразование. По сути, они представляют собой очень гибкий аспект HDF5; например, определяемый пользователем фильтр может обеспечить шифрование dataset HDF5.

  Примечание. Фильтр можно объявить как обязательный или необязательный.
  «Обязательный» — статус по умолчанию; необязательный статус должен быть явно объявлен.

  примечание: обязательный фильтр, который не определен или не определен, приводит к сбою всей операции вывода; если оно было применено, когда
  данные были записаны, такой фильтр приведет к сбою операции ввода.

  Примечание. В следующей таблице приведены необходимые характеристики фильтра.
  <table>
  <tr>
  <th></th>
  <th>Требуется FILTER_X недоступен</th>
  <th>FILTER_X доступен</th>
  </tr>
  <tr>
  <td>H5Pset_<FILTER_X></td>
  <td>Пройдет неудачно.</td>
  <td>Пройдет успешно.</td>
  </tr>
  <tr>
  <td>H5DЗапись с помощью FILTER_X set</td>
  <td>Будет неудачно.</td>
  <td>Успех; FILTER_X будет применен к
  данные.</td>
  </tr>
  <tr>
  <td>H5Dread с FILTER_X set</td>
  <td> завершится неудачно. </td>
  <td> завершится успешно. </td>
  </tr>
  </table>
  примечание: для dataset HDF5 можно установить дополнительный фильтр, даже если фильтр недоступен. Такой фильтр затем можно применить к dataset, когда он станет доступен в исходной системе или когда файл, содержащий dataset, будет обработан в системе, в которой он доступен.

  Примечание. Фильтр можно объявить как необязательный с помощью оператора
  flag #H5Z_FLAG_OPTIONAL с помощью H5Pset_filter().
  Примечание. Рассмотрим ситуацию, когда создаются файлы, которые обычно будут использоваться только в системах, где обычно доступен дополнительный (и вымышленный) фильтр FILTER_Z. Эти файлы можно создавать в системе A, в которой отсутствует FILTER_Z, создавать фрагментированные dataset в файлах с FILTER_Z, определенными в списке свойств создания dataset, и даже записывать данные в эти dataset. Заголовок object dataset будет указывать, что FILTER_Z связан с этим dataset. Но поскольку в системе A нет FILTER_Z, фрагменты dataset будут записываться без его применения.

  примечание: HDF5 имеет механизм определения того, действительно ли фрагменты записываются с помощью фильтров, указанных в заголовке object, поэтому, пока фильтр остается недоступным, система A сможет читать данные. Как только файл будет перемещен в систему B, где доступен FILTER_Z, HDF5 будет применять FILTER_Z к любым перезаписанным или новым данным, записанным в этих dataset. dataset
  фрагменты, записанные в системе B, будут нечитабельны в системе A; фрагменты, которые не были перезаписаны с момента записи в системе A, останутся читаемыми в системе A. Все фрагменты будут доступны для чтения в системе B.

  Примечание. В следующей таблице приведены сведения о поведении дополнительных фильтров.
  <table>
  <tr>
  <th></th>
  <th>FILTER_Z недоступен</th>
  <th>FILTER_Z доступен для encode и decode</th>
  <th>FILTER_Z доступен только для decode</th>
  </tr>
  <tr>
  <td>H5Pset_<FILTER_Z></td>
  <td>Завершится успешно.</td>
  <td>Завершится успешно.</td>
  <td>Завершится успешно.</td>
  </tr>
  <tr>
  <td>H5Dread с установленным FILTER_Z</td>
  <td>Завершится успешно, если FILTER_Z фактически
  не применялся к данным.</td>
  <td>Завершится успешно.</td>
  <td>Завершится успешно.</td>
  </tr>
  <tr>
  <td>H5Dwrite с установленным FILTER_Z</td>
  <td>Завершится успешно;
  FILTER_Z не будет применён к данным.</td>
  <td>Завершится успешно;
  К данным будет применен FILTER_Z. </td>
  <td> пройдет успешно; FILTER_Z не будет применяться к данным. </td>
  </tr>
  </table>
  примечание. Вышеуказанные принципы обычно применяются при использовании дополнительных фильтров HDF5, поскольку HDF5 делает все возможное для завершения операции, когда дополнительный фильтр недоступен.
  (Фильтр SZIP является исключением из этого правила; подробности см. в H5Pset_szip().)

  см.: \ref_filter_pipe, `H5G`

  , начиная с: 1.6.0

  </details>

  **Реализация C:** [H5Pocpl.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-595)

  Источник: [H5Ppublic.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2495) · [Адаптер LMX: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47751) · [H5Ppublic.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2761) · [Адаптер LMX: document.lm2:47751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4ad62bb2b585eb8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L47680)

  H5Pset_filter_callback() устанавливает пользовательскую callback фильтра `func` в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_filter_callback`](../../docs/core_catalog/bindings/document.lm2#L47680):**

  ```lm2
  document\hdf5\hdf5\H5Pset_filter_callback(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `op_data` является pointer на определяемые пользователем входные данные для callback и будет передан в callback.

  callback `func` определяет действия, которые приложение должно предпринять в случае сбоя фильтра. Прототип function следующий:
  H5Zpublic.h H5Z_filter_func_t_snip, где `filter` указывает, какой фильтр вышел из строя, `buf` и `buf_size` используются для передачи ошибочных данных, а op_data — необходимые входные данные для этой callback.

  Допустимые return value callback: #H5Z_CB_FAIL и #H5Z_CB_CONT.

  -------------------------------------------------------------------------
  function: H5Pset_filter_callback

  Назначение: устанавливает callback пользователя для списка свойств передачи dataset.  Эта callback определяет, что пользователь хочет делать в случае сбоя определенного фильтра.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1319)

  Источник: [H5Pdxpl.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1307) · [H5Ppublic.h:8228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8228) · [Адаптер LMX: document.lm2:47667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47667)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ecb2af2043b683ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L43654)

  1.8.5 function расширена для работы со списками свойств создания групп. 1.6.3 Ошибка в вычислении контрольной суммы в системах с прямым порядком байтов исправлена ​​в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fletcher32`](../../docs/core_catalog/bindings/document.lm2#L43654):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fletcher32(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_fletcher32

  Цель: Устанавливает контрольную сумму Fletcher32 EDC для списка свойств создания dataset или списка свойств создания группы.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pocpl.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1087)

  Источник: [H5Pocpl.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-1076) · [H5Ppublic.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2763) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_34c4cf1ba8885dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L46745)

  H5Pset_layout() устанавливает type storage, используемого для хранения необработанных данных для dataset. Эта function действительна только для списков свойств создания dataset.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_layout`](../../docs/core_catalog/bindings/document.lm2#L46745):**

  ```lm2
  document\hdf5\hdf5\H5Pset_layout(input_plist_id input_layout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для `layout`:
  - #H5D_COMPACT: сохранять необработанные данные в заголовке object dataset в файле. Это следует использовать только для dataset с небольшими объемами необработанных данных. Предельный размер необработанных данных составляет 64 КБ (65520 byte). Попытка создать dataset с необработанными данными, превышающими этот предел, приведет к сбою вызова H5Dcreate().
  - #H5D_CONTIGUOUS: необработанные данные сохраняются отдельно от заголовка object в одном большом фрагменте файла.
  - #H5D_CHUNKED: необработанные данные сохраняются отдельно от заголовка object в виде фрагментов данных в отдельных местах файла.
  - #H5D_VIRTUAL: рисовать необработанные данные из нескольких dataset в разных файлах.

  Обратите внимание, что компактная структура storage может повлиять на запись данных в dataset с помощью параллельных приложений. Подробности смотрите в примечании в документации H5Dwrite().
  1.10.0 #H5D_VIRTUAL добавлен в этот выпуск.

  -------------------------------------------------------------------------
  function: H5Pset_layout

  Назначение: задает расположение необработанных данных в файле.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdcpl.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1908)

  Источник: [H5Pdcpl.c:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-1898) · [H5Ppublic.h:6773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6773) · [Адаптер LMX: document.lm2:46734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46734)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7164b772c71a6eb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L47662)

  H5Pset_scaleoffset() устанавливает фильтр offset масштаба #H5Z_FILTER_SCALEOFFSET для dataset.

  **Результат:** \herr_t

  \par_compr_note

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_scaleoffset`](../../docs/core_catalog/bindings/document.lm2#L47662):**

  ```lm2
  document\hdf5\hdf5\H5Pset_scaleoffset(input_plist_id input_scale_type input_scale_factor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вообще говоря, сжатие со offset масштаба выполняет операцию масштабирования и/или offset для каждого значения данных и усекает полученное значение до минимального количества bit (MinBits) перед его сохранением. Текущий фильтр offset масштаба поддерживает integer datatype и datatype с плавающей запятой.

  Для integer datatype parameter `scale_type` должен иметь значение #H5Z_SO_INT (2). . parameter `scale_factor` обозначает MinBits.
  Если пользователь устанавливает значение H5Z_SO_INT_MINBITS_DEFAULT (0), , фильтр будет рассчитывать MinBits. Если для `scale_factor` установлено положительное integer, фильтр не выполняет никаких вычислений и просто использует число в качестве MinBits. Однако если пользователь задает MinBits меньше, чем то, что было бы сгенерировано фильтром, сжатие будет с потерями. Кроме того, MinBits, предоставленные пользователем, не могут превышать количество bit для хранения одного значения datatype dataset.

  Для datatype с плавающей запятой фильтр использует механизм упаковки данных GRiB, который предлагает два альтернативных method: E-масштабирование и D-масштабирование. Оба method представляют собой сжатие с потерями. Если для parameter scale_type установлено значение #H5Z_SO_FLOAT_DSCALE (0), , фильтр будет использовать method D-масштабирования; если установлено значение #H5Z_SO_FLOAT_ESCALE (1),
  , фильтр будет использовать method E-масштабирования. Поскольку реализован только method D-масштабирования, для `scale_type` следует установить значение
  #H5Z_SO_FLOAT_DSCALE или 0.

  При использовании method D-масштабирования исходные данные масштабируются по "D" — умножаются на 10 в степени `scale_factor`, а часть значения "significant" перемещается слева от десятичной точки. Следует соблюдать осторожность при установке десятичного числа `scale_factor`, чтобы целая часть имела достаточную точность, чтобы содержать соответствующую информацию о значении данных. Например, если для scale_factor установлено значение 2, число 104.561 будет 10456.1 после масштабирования "D".

  Последняя цифра 1 не является "significant" и сбрасывается в процессе округления. Пользователь должен убедиться, что после масштабирования и округления "D" значения данных находятся в диапазоне, который может быть представлен integer (того же размера, что и type с плавающей запятой).

  Допустимые значения для scale_type следующие:

  <table>
  <tr>
  <td>#H5Z_SO_FLOAT_DSCALE (0)</td>
  <td>type с плавающей запятой, с использованием method переменной MinBits</td>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_ESCALE (1)</td>
  <td>type с плавающей запятой, с использованием фиксированного method MinBits</td>
  </tr>
  <tr>
  <td>#H5Z_SO_INT (2)</td>
  <td>integer type</td>
  </tr>
  </table>

  Значение `scale_factor` варьируется в зависимости от значения, присвоенного `scale_type`:

  <table>
  <tr>
  <th>`scale_type` value</th>
  <th>`scale_factor` description</th>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_DSCALE</td>
  <td> Обозначает десятичный масштабный коэффициент для D-масштабирования и может быть положительным, отрицательным или нулевым. Это текущая реализация библиотеки. </td>
  </tr>
  <tr>
  <td>#H5Z_SO_FLOAT_ESCALE</td>
  <td> Обозначает MinBits для электронного масштабирования и должно быть положительным integer.
  В настоящее время это не реализовано библиотекой. </td>
  </tr>
  <tr>
  <td>#H5Z_SO_INT</td>
  <td> Обозначает MinBits и должно быть положительным integer или
  #H5Z_SO_INT_MINBITS_DEFAULT (0). Если оно меньше 0, библиотека сбросит его до 0, поскольку оно не реализовано.
  </td>
  </tr>
  </table>
  Как и другие фильтры ввода-вывода, поддерживаемые библиотекой HDF5, приложение, использующее фильтр offset масштаба, должно хранить данные в фрагментированном storage.

  В этом выпуске представлена ​​подпрограмма 1.8.8 Fortran90.

  -------------------------------------------------------------------------
  function: H5Pset_scaleoffset

  Цель: установка фильтра offset масштаба для списка свойств создания dataset и parameter, заданных пользователем.

  parameter: scale_factor:
  для integer datatype этот parameter будет равен минимальным bit. Если для этого значения установлено значение 0, фильтр ScaleOffset вычислит минимальные bit.

  Для datatype с плавающей запятой. Для method с переменным минимальным количеством bit это будет десятичная точность фильтра. Для method с фиксированным минимальным количеством bit это будет минимальный bit фильтра.
  1 для фиксированных минимальных bit с плавающей запятой, другие значения, для integer datatype

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdcpl.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3036)

  Источник: [H5Pdcpl.c:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3010) · [H5Ppublic.h:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6902) · [Адаптер LMX: document.lm2:47650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47650)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_695a1cda07a3356d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L43670)

  ------------------------------------------------------------------------- function: H5Pset_shuffle

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shuffle`](../../docs/core_catalog/bindings/document.lm2#L43670):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shuffle(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: устанавливает method перетасовки для постоянного фильтра на H5Z_FILTER_SHUFFLE и byte datatype array, который нужно перетасовать.

  </details>

  **Реализация C:** [H5Pdcpl.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2944)

  Источник: [H5Pdcpl.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2932) · [H5Ppublic.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6737) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ddd97151353fae5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L57335)

  ------------------------------------------------------------------------- function: H5Pset_szip

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_szip`](../../docs/core_catalog/bindings/document.lm2#L57335):**

  ```lm2
  document\hdf5\hdf5\H5Pset_szip(input_plist_id input_options_mask input_pixels_per_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: устанавливает method сжатия для постоянного или временного конвейера фильтров (в зависимости от того, является ли PLIST_ID списком свойств создания dataset или передачи) на H5Z_FILTER_SZIP. Szip — это специальный пакет сжатия, который считается подходящим для научных данных.

  </details>

  **Реализация C:** [H5Pdcpl.c:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2879)

  Источник: [H5Pdcpl.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2865) · [H5Ppublic.h:7168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7168) · [Адаптер LMX: document.lm2:57322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57322)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12f7bb9990a1241d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L51769)

  src_file_name. dataset может еще не существовать. Имя dataset можно указать с помощью оператора `printf` в стиле C, как описано ниже. H5Pset_virtual() сопоставляет элементы виртуального dataset (VDS), описанного идентификатором виртуального dataspace `vspace_id`, с элементами исходного dataset, описанными идентификатором dataspace исходного dataset `src_space_id.`. Исходный dataset идентифицируется по имени файла, в котором он расположен, src_file_name, и имени dataset. `src_dset_name.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual`](../../docs/core_catalog/bindings/document.lm2#L51769):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual(input_dcpl_id input_vspace_id input_src_file_name input_src_dset_name input_src_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Операторы форматирования `printf` в стиле C:
  Форматирование `printf` в стиле C позволяет указать шаблон в имени исходного файла или dataset. string имен файлов и dataset рассматриваются как литералы, за исключением следующих замен:
  <table>
  <tr>
  <td>\TText{%%}</td>
  <td>Заменено одним символом \TText{%} (процент).</td>
  </tr>
  <tr>
  <td> %\<d\>b </td>
  <td>Где \<d\> — ось измерения виртуального dataset. (на основе 0) и \TText{b} указывает, что следует использовать количество блоков выделения в этом измерении. Полное выражение (например, \TText{%0b}) заменяется одним числовым значением, когда сопоставление оценивается во время доступа VDS. Пример кода для многих сопоставлений исходных и виртуальных dataset доступен в главе "Examples of Source to Virtual Dataset Mapping" в <a href="https://\RFCURL/HDF5-VDS-requirements-use-cases-2014-12-10.pdf">
  RFC: HDF5 Virtual Dataset</a>.
  </td>
  </tr>
  </table>
  . Если для имен исходного файла или dataset используется форма printf, выбор в dataspace исходного dataset должен иметь фиксированный размер.

  Если драйвер семейства используется для исходных файлов сопоставления `printf`, необходимо соблюдать особую осторожность. В этом случае код VDS сначала расширяет имя файла `snprintf`, а затем - драйвером семейства. Это означает, что хотя спецификатор format для номера блока VDS вставляется нормально, спецификатор format для номера member драйвера файла семейства должен быть экранирован, чтобы он распознавался как спецификатор format только при втором запуске через `snprintf.`. В качестве примера можно использовать \TText{%%06d} в качестве спецификатора format номера файла-member в имени исходного файла.

  Разрешение исходного файла:
  При доступе к исходному dataset, находящемуся в другом файле, библиотека будет искать исходный файл `src_file_name`, как описано.
  ниже:
  Если `src_file_name` — это \TText{.} (точка), то он относится к файлу, содержащему виртуальный dataset.
  Если `src_file_name` — относительный путь, выполните следующие действия.
  выполнено:
  - Библиотека получит префикс(ы), установленные в переменной среды `HDF5_VDS_PREFIX`, и попытается добавить каждый префикс к `src_file_name`, чтобы сформировать новый `src_file_name.`. Если новый src_file_name не существует или если `HDF5_VDS_PREFIX` не установлен, библиотека получит набор префиксов через H5Pset_virtual_prefix() и добавьте его к `src_file_name`, чтобы сформировать новый `src_file_name.`. Если новый `src_file_name` не существует или префикс не устанавливается с помощью H5Pset_virtual_prefix(), тогда получается путь к файлу, содержащему виртуальный dataset. Этот путь может быть абсолютным путем или текущим рабочим каталогом плюс относительный путь к этому файлу при его создании/открытии. Библиотека добавит этот путь к `src_file_name`, чтобы сформировать новый `src_file_name.`.
  - Если новый `src_file_name` не существует, то библиотека будет искать `src_file_name` и соответственно вернет неудачу/успех.
  Если `src_file_name` является абсолютным путем, библиотека сначала попытается найти `src_file_name.`. Если `src_file_name` не существует, из src_file_name удаляются пути к каталогам, чтобы сформировать новый src_file_name. Затем поиск нового `src_file_name` повторяет те же шаги, которые описаны выше для относительного пути. См. примеры ниже, иллюстрирующие, как `src_file_name` удаляется с образованием нового `src_file_name.`.

  Обратите внимание, что `src_file_name` считается абсолютным путем, если выполняется следующее условие:
  В Unix первым символом `src_file_name` является косая черта (\TText{/}).\n Например, рассмотрим `src_file_name` из {/tmp/A.h5}. Если этот исходный файл не существует, новый src_file_name после удаления будет \TText{A.h5}.
  Для Windows есть корпуса 6:
  1. `src_file_name`  — это абсолютный диск с абсолютным путем.\n Например, рассмотрим `src_file_name` \TText{/tmp/A.h5}.
  Если этот исходный файл не существует, новый `src_file_name` после удаления будет \TText{A.h5}.
  2. `src_file_name`  — абсолютный путь без указания имени диска.\n Например, рассмотрим `src_file_name`
  {/tmp/A.h5}. Если этот исходный файл не существует, новый src_file_name после удаления будет \TText{A.h5}.
  3. `src_file_name`  — это абсолютный диск с относительным путем.\n Например, рассмотрим `src_file_name` \TText{/tmp/A.h5}.
  Если этот исходный файл не существует, новый `src_file_name` после удаления будет \TText{tmp/A.h5}.
  4. `src_file_name`  имеет format UNC (унифицированное соглашение об именах) с именем сервера, общим именем и путем.\n Например, рассмотрим `src_file_name` из \TText{/tmp/A.h5}.
  Если этот исходный файл не существует, новый `src_file_name` после удаления будет \TText{A.h5}.
  5. `src_file_name`  — это длинный format UNC (унифицированное соглашение об именах), содержащий имя сервера, имя общего ресурса и путь.\n Например, рассмотрим `src_file_name` из \TText{/tmp/A.h5}.
  Если этот исходный файл не существует, новый `src_file_name` после удаления будет \TText{A.h5}.
  6. `src_file_name`  имеет длинный format UNC (унифицированное соглашение об именах) с абсолютным диском и абсолютным путем.\n Например, рассмотрим `src_file_name` из \TText{/tmp/A.h5}.
  Если этот исходный файл не существует, новый `src_file_name` после удаления будет \TText{A.h5}.

  1.10.2 A Внесено изменение в method поиска исходных файлов VDS.

  -------------------------------------------------------------------------
  function: H5Pset_virtual

  Цель: Сопоставляет элементы виртуального dataset, описанного идентификатором виртуального dataspace vspace_id, с элементами исходного dataset, описанными идентификатором dataspace исходного dataset src_space_id.  Исходный dataset идентифицируется по имени файла, в котором он расположен, src_file_name и имени dataset src_dset_name.

  В качестве побочного эффекта method layout изменен на H5D_VIRTUAL.

  см.: <a href="https://\RFCURL/HDF5-VDS-requirements-use-cases-2014-12-10.pdf"> Обзор виртуального dataset</a>

  \see_virtual

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2111)

  Источник: [H5Pdcpl.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2093) · [H5Ppublic.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7170) · [Адаптер LMX: document.lm2:51748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b85f80eea091d7bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L48076)

  H5Pset_virtual_prefix() устанавливает префикс, который будет применяться к пути любых пройденных исходных файлов VDS. Префикс добавляется к имени файла, хранящемуся в виртуальном файле VDS, заданном с помощью H5Pset_virtual().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_prefix`](../../docs/core_catalog/bindings/document.lm2#L48076):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_prefix(input_dapl_id input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Префикс указывается в выделенном пользователем buffer `prefix` и устанавливается в списке свойств доступа к dataset `dapl_id.`. buffer не должен освобождаться до тех пор, пока список свойств не будет закрыт.

  \see_virtual

  -------------------------------------------------------------------------
  function: H5Pset_virtual_prefix

  Цель: установить префикс, который будет применяться к пути к любым проходимым файлам VDS.

  Если префикс начинается с ${ORIGIN}, он будет заменен абсолютным путем к каталогу файла HDF5, содержащего dataset.

  Если префикс — ".", префикс применяться не будет.

  Это свойство может быть перезаписано переменной среды HDF5_VDS_PREFIX.

  с: 1.10.2

  </details>

  **Реализация C:** [H5Pdapl.c:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1490)

  Источник: [H5Pdapl.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1471) · [H5Ppublic.h:7760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7760) · [Адаптер LMX: document.lm2:48054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a3f67c135f8cb93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L52411)

  H5Pset_virtual_printf_gap() устанавливает список свойств доступа для виртуального dataset `dapl_id`, чтобы указать библиотеке прекратить поиск сопоставленных данных, хранящихся в файлах и/или dataset с именами в стиле printf, после того, как файлы и/или dataset gap_size не найдены. Найденные исходные файлы и dataset будут определять размер неограниченного виртуального dataset с помощью сопоставлений в стиле printf.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_printf_gap`](../../docs/core_catalog/bindings/document.lm2#L52411):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_printf_gap(input_dapl_id input_gap_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рассмотрим следующие примеры, в которых регулярно расположенные блоки виртуального dataset сопоставляются с dataset с именами d-1, d-2, d-3, ..., d-N, ... :

  Если dataset d-2 отсутствует, а для `gap_size` установлено значение 0, то виртуальный dataset будет содержать только данные, найденные в d-1.
  Если d-2 и d-3 отсутствуют, а для `gap_size` установлено значение 2, то виртуальный dataset будет содержать данные из d-1, d-3, ..., d-N, ... .  Блоки, сопоставленные с d-2 и d-3, будут заполнены в соответствии с настройкой значения заполнения виртуального dataset.

  \see_virtual

  -------------------------------------------------------------------------
  function: H5Pset_virtual_printf_gap

  Цель: устанавливает список свойств доступа для виртуального dataset dapl_id, чтобы указать библиотеке прекратить поиск сопоставленных данных, хранящихся в файлах и/или dataset с именами в стиле printf, после того, как файлы и/или dataset gap_size не найдены.  Найденные исходные файлы и dataset определят размер неограниченного VDS с помощью printf.
  -стилевые сопоставления.

  Например, если равномерно расположенные блоки VDS сопоставлены с dataset с именами d-1, d-2, d-3, ..., d-N, ... и d-2, dataset отсутствует, а для gap_size установлено значение 0, то VDS будет содержать только данные, найденные в d-1.  Если d-2 и d-3 отсутствуют, а для gap_size установлено значение 2, то VDS будет содержать данные из d-1, d-3, ..., d-N, .... Блоки, которые сопоставлены с d-2 и d-3 будут заполнены в соответствии с настройкой значения заполнения VDS.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1219)

  Источник: [H5Pdapl.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1195) · [H5Ppublic.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7786) · [Адаптер LMX: document.lm2:52397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07974b37e92f6369).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52866)

  H5Pset_virtual_spatial_tree() устанавливает flag дерева использования для списка свойств создания dataset. `dcpl_id.` dataset, созданные с помощью списка свойств создания dataset `dcpl_id`, будут строить пространственное дерево и использовать его в попытке оптимизировать операции проверки пересечений при сопоставлениях, когда для `use_tree` установлено значение true.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_spatial_tree`](../../docs/core_catalog/bindings/document.lm2#L52866):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_spatial_tree(input_dcpl_id input_use_tree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование пространственного дерева ускорит процесс поиска по сопоставлениям для определения тех, которые содержат пересечения с выбранной пользователем областью.
  Если дерево отключено, все сопоставления будут просто перебираться и проверяться напрямую.

  В некоторых рабочих процессах затраты на создание дерева могут перевешивать время, сэкономленное на чтении. В этом случае отключение этого свойства приведет к повышению производительности, хотя ожидается, что почти во всех случаях использование дерева в сети принесет пользу.

  -----------------------------------------------------------------------------
  function: H5Pset_virtual_spatial_tree

  Цель:

  Установите DAPL для построения пространственного дерева и используйте его при поиске по сопоставлениям VDS.

  Использование пространственного дерева ускорит процесс поиска по сопоставлениям для определения тех, которые содержат пересечения с выбранной пользователем областью.
  Если дерево отключено, все сопоставления будут просто перебираться и проверяться напрямую.

  В некоторых рабочих процессах затраты на создание дерева могут перевешивать время, сэкономленное на чтении. В этом случае отключение этого свойства приведет к повышению производительности, хотя ожидается, что почти во всех случаях использование дерева в сети принесет пользу.

  с: 2.0.0

  </details>

  **Реализация C:** [H5Pdapl.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1633)

  Источник: [H5Pdapl.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1608) · [H5Ppublic.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6563) · [Адаптер LMX: document.lm2:52854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52854)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88c150cdd15b5f83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L46777)

  H5Pset_virtual_view() принимает список свойств доступа для виртуального dataset `dapl_id` и flag `view` и устанавливает представление VDS в соответствии со значением flag.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_virtual_view`](../../docs/core_catalog/bindings/document.lm2#L46777):**

  ```lm2
  document\hdf5\hdf5\H5Pset_virtual_view(input_dapl_id input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если для `view` установлено значение #H5D_VDS_FIRST_MISSING, представление включает все данные до первых отсутствующих сопоставленных данных. Этот параметр обеспечивает представление, содержащее только непрерывные данные, начиная с первого элемента данных dataset. Любой разрыв непрерывности прекращает просмотр.

  Если для `view` установлено значение #H5D_VDS_LAST_AVAILABLE, представление включает все доступные сопоставленные данные.

  Отсутствующие сопоставленные данные заполняются значением заполнения, установленным в списке свойств создания VDS.

  \see_virtual

  -------------------------------------------------------------------------
  function: H5Pset_virtual_view

  Цель: Берет список свойств доступа для виртуального dataset dapl_id и flag представления и устанавливает представление VDS в соответствии со значением flag.  Представление будет включать все данные до того, как будут обнаружены первые отсутствующие сопоставленные данные, если flag установлен на H5D_VDS_FIRST_MISSING, или все доступные сопоставленные данные, если flag установлен на H5D_VDS_LAST_AVAIALBLE.  Отсутствующие сопоставленные данные будут заполнены значением заполнения в соответствии с настройками свойства создания VDS.  Для VDS с неограниченным количеством сопоставлений представление определяет экстент.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1079)

  Источник: [H5Pdapl.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1061) · [H5Ppublic.h:7828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7828) · [Адаптер LMX: document.lm2:46766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6865cd34bcebcca2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Cache и буферизация

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `rdcc_nslots`, `rdcc_nbytes`, `rdcc_w0`, `threshold`, `alignment`, `tconv`, `bkg` | Ёмкость cache/буфера, число хеш-слотов и политика вытеснения; threshold/alignment задают выравнивание, tconv/bkg — рабочую память преобразования типов. |

- [`document\hdf5\H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54840)

  H5Pget_alignment() извлекает текущие настройки свойств alignment из списка свойств доступа к файлу. Пороговые pointer и/или pointer `alignment` могут быть null pointer (NULL).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_alignment`](../../docs/core_catalog/bindings/document.lm2#L54840):**

  ```lm2
  document\hdf5\hdf5\H5Pget_alignment(input_fapl_id input_threshold input_alignment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfapl.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1117)

  Источник: [H5Ppublic.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3390) · [Адаптер LMX: document.lm2:54829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54829) · [H5Ppublic.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3410) · [Адаптер LMX: document.lm2:54829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8501c5765d22aec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L55050)

  H5Pget_all_coll_metadata_ops() извлекает настройку чтения коллективных метаданных из списка свойств доступа `plist_id` в `is_collective.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L55050):**

  ```lm2
  document\hdf5\hdf5\H5Pget_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \sa_metadata_ops

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5210)

  Источник: [H5Ppublic.h:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5589) · [Адаптер LMX: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55039) · [H5Ppublic.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5608) · [Адаптер LMX: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5abb73e13b9bb8e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L55225)

  H5Pget_buffer() считывает значения, ранее установленные с помощью H5Pset_buffer().

  **Результат:** Возвращает размер buffer в byte в случае успеха; в противном случае 0 в случае сбоя.

  **Форма вызова [`H5Pget_buffer`](../../docs/core_catalog/bindings/document.lm2#L55225):**

  ```lm2
  document\hdf5\hdf5\H5Pget_buffer(input_plist_id input_tconv input_bkg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.6.0 type возвращаемого значения изменен с `hsize_t` на `size_t.`
  1.4.0 type возвращаемого значения изменен на `hsize_t.`

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1138)

  Источник: [H5Ppublic.h:7888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7888) · [Адаптер LMX: document.lm2:55215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55215) · [H5Ppublic.h:7910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7910) · [Адаптер LMX: document.lm2:55215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e693514357af6e12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54880)

  H5Pget_cache() извлекает максимально возможное количество элементов в cache фрагментов необработанных данных, максимально возможное количество byte в cache фрагментов необработанных данных и значение политики вытеснения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_cache`](../../docs/core_catalog/bindings/document.lm2#L54880):**

  ```lm2
  document\hdf5\hdf5\H5Pget_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любые (или все) argument могут быть null pointer, и в этом случае соответствующие данные не возвращаются.

  Обратите внимание, что parameter `mdc_nelmts` больше не используется.

  1.8.0 Использование parameter `mdc_nelmts` прекращено.
  Конфигурация cache метаданных управляется с помощью H5Pset_mdc_config() и H5Pget_mdc_config()
  1.6.0 . parameter `rdcc_nbytes` и `rdcc_nslots` изменены с type int на size_t.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfapl.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2199)

  Источник: [H5Ppublic.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3411) · [Адаптер LMX: document.lm2:54865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54865) · [H5Ppublic.h:3445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3445) · [Адаптер LMX: document.lm2:54865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54865)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9e46fe4a7350f973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L55060)

  {Режим по умолчанию:} Независимый (\TText{0}) H5Pget_coll_metadata_write() извлекает настройки записи коллективных метаданных из свойства доступа к файлу в `is_collective.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L55060):**

  ```lm2
  document\hdf5\hdf5\H5Pget_coll_metadata_write(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \sa_metadata_ops

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:5732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5732)

  Источник: [H5Ppublic.h:5638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5638) · [Адаптер LMX: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55039) · [H5Ppublic.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5656) · [Адаптер LMX: document.lm2:55039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b1098cf0f63cb096).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55706)

  H5Pget_elink_file_cache_size() извлекает количество файлов, которые могут оставаться открытыми в cache открытых файлов по внешней ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L55706):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.8.7

  </details>

  **Реализация C:** [H5Pfapl.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2958)

  Источник: [H5Ppublic.h:3584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3584) · [Адаптер LMX: document.lm2:55696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55696) · [H5Ppublic.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3600) · [Адаптер LMX: document.lm2:55696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55696)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7a2c0659df534fa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54723)

  H5Pget_file_space_page_size() извлекает размер страницы файлового пространства для постраничного агрегирования в parameter `fsp_size.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L54723):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_page_size(input_plist_id input_fsp_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию библиотека имеет размер 4 КБ (4096), если `fsp_size` ранее не был установлен посредством вызова H5Pset_file_space_page_size().

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfcpl.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1414)

  Источник: [H5Ppublic.h:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2837) · [Адаптер LMX: document.lm2:54713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54713) · [H5Ppublic.h:2857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2857) · [Адаптер LMX: document.lm2:54713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00d293aa7993d048).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54673)

  Возвращает текущий минимальный размер (в byte) новых выделенных блоков метаданных. Этот параметр извлекается из списка свойств доступа к файлам `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L54673):**

  ```lm2
  document\hdf5\hdf5\H5Pget_meta_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение устанавливается функцией H5Pset_meta_block_size() и извлекается из списка свойств доступа к файлу `fapl_id.`.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2578)

  Источник: [H5Ppublic.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3933) · [Адаптер LMX: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54663) · [H5Ppublic.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3952) · [Адаптер LMX: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f46374cc55dcbad5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L55640)

  H5Pget_metadata_read_attempts() извлекает количество попыток чтения, заданное в списке свойств доступа к файлу `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L55640):**

  ```lm2
  document\hdf5\hdf5\H5Pget_metadata_read_attempts(input_plist_id input_attempts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для списка свойств доступа к файлу по умолчанию полученное значение будет зависеть от того, устанавливает ли пользователь количество попыток через H5Pset_metadata_read_attempts():

  <ul>

  <li>. Если для количества попыток установлено значение N, возвращаемое значение будет N.
  <li>Если количество попыток не установлено, возвращаемое значение будет значением по умолчанию для доступа, отличного от SWMR (1). SWMR  — сокращение от «одна запись/множество чтения».
  </ul>

  Для списка свойств доступа к файлу указанного файла HDF5 полученное значение будет зависеть от способа открытия файла и от того, задает ли пользователь количество попыток чтения через H5Pset_metadata_read_attempts():

  <ul>
  <li>. Для файла, открытого с доступом SWMR:

  <ul>
  <li> Если для количества попыток установлено значение N, возвращаемое значение будет равно N.
  <li> Если количество попыток не установлено, возвращаемое значение будет значением по умолчанию для доступа SWMR (100).
  </ul>
  <li>. Для файла, открытого без доступа SWMR, полученное значение всегда будет значением по умолчанию для доступа без SWMR (1). Значение устанавливается через H5Pset_metadata_read_attempts() не оказывает никакого влияния на доступ, отличный от SWMR.
  </ul>

  Режимы отказа

  Когда список входных свойств не является списком свойств доступа к файлу.

  Когда библиотеке не удается получить количество попыток чтения из списка свойств доступа к файлу.

  Примеры

  Первый пример иллюстрирует два случая получения количества попыток чтения из списка свойств доступа к файлу по умолчанию.

  H5Pget_metadata_read_attempts.1.c

  Второй пример иллюстрирует два случая получения количества попыток чтения из списка свойств доступа к файлу файла, открытого с доступом SWMR.

  H5Pget_metadata_read_attempts.2.c

  Третий пример иллюстрирует два случая получения количества попыток чтения из списка свойств доступа к файлу файла, открытого с доступом, отличным от SWMR.

  H5Pget_metadata_read_attempts.3.c

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4512)

  Источник: [H5Ppublic.h:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3953) · [Адаптер LMX: document.lm2:55630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55630) · [H5Ppublic.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4034) · [Адаптер LMX: document.lm2:55630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_76c0fb75168c905c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55564)

  H5Pget_page_buffer_size() извлекает `buf_size`, максимальный размер страничного buffer в byte, `min_meta_perc`, минимальный процент метаданных и `min_raw_perc`, минимальный процент необработанных данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L55564):**

  ```lm2
  document\hdf5\hdf5\H5Pget_page_buffer_size(input_plist_id input_buf_size input_min_meta_perc input_min_raw_perc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:5811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5811)

  Источник: [H5Ppublic.h:4098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4098) · [Адаптер LMX: document.lm2:55549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55549) · [H5Ppublic.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4123) · [Адаптер LMX: document.lm2:55549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55549)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_382cd67fd9d28192).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55332)

  H5Pget_sieve_buf_size() извлекает размер, текущий максимальный размер сеточного buffer данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L55332):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sieve_buf_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение устанавливается функцией H5Pset_sieve_buf_size() и извлекается из списка свойств доступа к файлу fapl_id.

  1.6.0 . parameter `size` изменился с type `hsize_t` на `size_t`.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2649)

  Источник: [H5Ppublic.h:4125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4125) · [Адаптер LMX: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55314) · [H5Ppublic.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4145) · [Адаптер LMX: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a308f143458dd077).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L52650)

  H5Pset_alignment() устанавливает свойства alignment списка свойств доступа к файлу, так что любой файловый object, размер которого больше или равен `threshold` byte, будет выровнен по address, кратному `alignment.`. address относятся к концу пользовательского блока; alignment рассчитывается путем вычитания размера пользовательского блока из абсолютного address файла, а затем корректировки address, кратного `alignment.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_alignment`](../../docs/core_catalog/bindings/document.lm2#L52650):**

  ```lm2
  document\hdf5\hdf5\H5Pset_alignment(input_fapl_id input_threshold input_alignment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения по умолчанию для `threshold` и `alignment` — одно, что подразумевает отсутствие alignment. Обычно значения по умолчанию обеспечивают наилучшую производительность при однопроцессном доступе к файлу. Для MPI IO  и других параллельных систем выберите alignment, кратное размеру блока диска.

  Если стратегия обработки файлового пространства установлена на
  #H5F_FSPACE_STRATEGY_PAGE, то alignment, установленное с помощью этой процедуры, игнорируется. Стратегия обработки файлового пространства задается H5Pset_file_space_strategy().

  -------------------------------------------------------------------------
  function: H5Pset_alignment

  Цель: устанавливает свойства alignment списка свойств доступа к файлу, чтобы любой файловый object >= THRESHOLD byte был выровнен по address, кратному ALIGNMENT.  address указаны относительно конца пользовательского блока; alignment рассчитывается путем вычитания размера пользовательского блока из абсолютного address файла, а затем корректировки address, кратного ALIGNMENT.

  Значения по умолчанию для THRESHOLD и ALIGNMENT — одно, что подразумевает отсутствие alignment.  Обычно значения по умолчанию обеспечивают наилучшую производительность при однопроцессном доступе к файлу.
  Для MPI-IO  и других параллельных систем выберите alignment, кратное размеру дискового блока.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfapl.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1080)

  Источник: [H5Pfapl.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1058) · [H5Ppublic.h:4201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4201) · [Адаптер LMX: document.lm2:52635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52635)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcd005d9a9f3ec4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52964)

  H5Pset_all_coll_metadata_ops() устанавливает режим ввода-вывода метаданных для операций чтения в списке свойств доступа `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_all_coll_metadata_ops`](../../docs/core_catalog/bindings/document.lm2#L52964):**

  ```lm2
  document\hdf5\hdf5\H5Pset_all_coll_metadata_ops(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При параллельном вводе-выводе все операции записи метаданных должны быть коллективными. Если `is_collective` — это \TText{1}, это свойство указывает, что библиотека HDF5 будет выполнять все операции чтения метаданных коллективно; если `is_collective` равен \TText{0}, такие операции можно выполнять независимо.

  Пользователи должны знать, что некоторые операции HDF5 потенциально могут привести к чтению метаданных. К ним относятся открытие dataset, datatype или группы; чтение атрибута; или вызов \Emph{get info}, например, для получения информации о группе с помощью H5Fget_info(). При выполнении таких вызовов в context параллельного ввода-вывода необходимо учитывать требования коллективного ввода-вывода.

  Если это свойство является коллективным в списке свойств доступа к файлу, который используется при создании или открытии файла, то библиотека HDF5 предполагает, что все операции чтения метаданных, выполняемые для этого идентификатора файла, будут выполняться коллективно со всех рангов, независимо от индивидуальных настроек конкретной операции. Если это предположение не будет соблюдено, в cache метаданных произойдет повреждение, и поведение HDF5 будет неопределенным.

  Альтернативно, пользователь может пожелать избежать глобальной установки этого свойства в списке свойств доступа к файлу и индивидуально установить его в конкретных списках свойств доступа к object (dataset, группа, ссылка, datatype, списки свойств доступа к атрибутам) для определенных операций. Это будет означать, что только операции, выданные с таким списком свойств доступа, будут вызываться коллективно, а другие операции потенциально могут вызываться независимо.

  Однако существует несколько операций HDF5, которые могут выполнять чтение метаданных, но не имеют списка свойств в своих signature function, позволяющих передавать свойство коллективного требования. Для этих операций единственным вариантом является установка свойства глобального коллективного требования на
  список свойств доступа к файлам; в противном случае чтение метаданных, которое может быть инициировано этими операциями, будет выполняться каждым процессом независимо.

  function, которые не поддерживают список свойств доступа, но которые могут вызывать чтение метаданных, перечислены в `maybe_metadata_reads`.

  -------------------------------------------------------------------------
  function: H5Pset_all_coll_metadata_ops

  Цель: сообщить библиотеке, будут ли операции чтения метаданных выполняться коллективно (1) или нет (0). По умолчанию независима.
  В коллективном режиме библиотека оптимизирует доступ к операциям с метаданными файла.

  Примечание. Эта процедура принимает списки свойств доступа к файлам, списки свойств доступа к ссылкам, списки свойств доступа к атрибутам, списки свойств доступа к dataset, списки свойств группового доступа и списки свойств доступа к именованным datatype.

  внимание: как отмечалось выше, в cache метаданных будет внесено повреждение, а поведение библиотеки HDF5 будет неопределенным, если существуют оба следующих условия:
  - Файл создается или открывается со списком свойств доступа к файлу, в котором для свойства коллективного ввода-вывода метаданных установлено значение \TText{1}.
  - Вызывается любая function, которая запускает независимое чтение метаданных, пока файл остается открытым с этим списком свойств доступа к файлу.

  Внимание: выше описан подход, позволяющий избежать коррупционного риска.

  \sa_metadata_ops

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:5162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5162)

  Источник: [H5Pfapl.c:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5144) · [H5Ppublic.h:5520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5520) · [Адаптер LMX: document.lm2:52952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0049f74eb042f499).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L56291)

  Учитывая список свойств передачи dataset, H5Pset_buffer() устанавливает максимальный размер для buffer преобразования type и фонового buffer и дополнительно предоставляет pointer на buffer, выделенные приложением. Если размер buffer меньше, чем весь объем данных, передаваемых между приложением и файлом, и требуется buffer преобразования type или фоновый buffer, то будет использоваться полосовой анализ.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_buffer`](../../docs/core_catalog/bindings/document.lm2#L56291):**

  ```lm2
  document\hdf5\hdf5\H5Pset_buffer(input_plist_id input_size input_tconv input_bkg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что существуют требования к минимальному размеру buffer. Полосной анализ может разбить данные только по первому измерению, поэтому buffer должен быть достаточно большим, чтобы вместить полный срез, охватывающий все оставшиеся измерения. Например, при выделении гиперплиты \TText{100x200x300} простого dataspace buffer должен быть достаточно большим, чтобы вместить элементы данных \TText{1x200x300}. При выделении гиперплиты \TText{100x200x300x150} простого dataspace buffer должен быть достаточно большим, чтобы вместить {1x200x300x150} элементов данных.

  Если `tconv` и/или `bkg` являются null pointer, то buffer будут выделены и освобождены во время передачи данных.

  Значение по умолчанию для максимального buffer — 1 MiB.

  1.6.0 parameter `size` изменен с type hsize_t на `size_t.`
  1.4.0 . parameter `size` изменен на type hsize_t.

  -------------------------------------------------------------------------
  function: H5Pset_buffer

  Цель: Учитывая список свойств передачи dataset, установите максимальный размер для buffer преобразования type и фонового buffer и, при необходимости, укажите pointer на buffer, выделенные приложением.
  Если размер buffer меньше, чем весь объем данных, передаваемых между приложением и файлом, и требуется buffer преобразования type или фоновый buffer, то будет использоваться полосовой анализ.

  Если TCONV и/или BKG являются null pointer, то buffer будут выделены и освобождены во время передачи данных.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1099)

  Источник: [H5Pdxpl.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1080) · [H5Ppublic.h:8104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8104) · [Адаптер LMX: document.lm2:56275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7ef6e5ada1485523).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52832)

  H5Pset_cache() устанавливает количество элементов, общее количество byte и значение политики вытеснения для всех dataset в файле в списке свойств доступа к файлу.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_cache`](../../docs/core_catalog/bindings/document.lm2#L52832):**

  ```lm2
  document\hdf5\hdf5\H5Pset_cache(input_plist_id input_mdc_nelmts input_rdcc_nslots input_rdcc_nbytes input_rdcc_w0)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cache фрагментов необработанных данных вставляет фрагменты в cache, сначала вычисляя хеш-значение с использованием адреса фрагмента, а затем используя это хэш-значение в качестве index фрагмента в таблице кэшированных фрагментов. Другими словами, размер этой hash table и количество возможных хеш-значений определяются parameter `rdcc_nslots`. Если другой фрагмент в cache имеет такое же значение хеш-функции, произойдет коллизия, которая снизит эффективность. Если вставка фрагмента в cache приведет к тому, что cache станет слишком большим, тогда cache будет сокращен в соответствии с parameter `rdcc_w0`.

  parameter `mdc_nelmts` больше не используется; любое значение, переданное в этом parameter, будет игнорироваться.

  Мотивация: настройку parameter cache фрагментов необработанных данных можно выполнить с помощью H5Pset_cache(), H5Pset_chunk_cache(),
   или их комбинации. H5Pset_cache() используется для настройки parameter cache фрагментов для всех dataset через глобальную настройку файла, а H5Pset_chunk_cache() используется для настройки parameter cache фрагментов для отдельных dataset. Когда используются оба parameter, parameter, установленные с помощью H5Pset_chunk_cache(), переопределяют любые parameter, установленные с помощью H5Pset_cache().

  1.8.0 . Использование parameter `mdc_nelmts` прекращено.
  Конфигурация cache метаданных управляется с помощью H5Pset_mdc_config() и H5Pget_mdc_config().
  1.6.0 . parameter `rdcc_nbytes` и `rdcc_nelmts` изменены с type int на size_t.

  Примечание. Оптимальные parameter cache фрагментов могут сильно различаться в зависимости от структуры данных и шаблонов доступа. Например, для dataset с низкими требованиями к производительности изменение настроек cache может сэкономить memory.

  Примечание. Примечание. Кэширование фрагментов необработанного dataset в настоящее время не поддерживается при использовании драйверов ввода-вывода MPI и MPI POSIX file в режиме чтения/записи; см. H5Pset_fapl_mpio(). При использовании этого файлового драйвера все вызовы H5Dread() и H5Dwrite() будут обращаться к
  непосредственно на диск, и H5Pset_cache() не повлияет на производительность.

  Примечание. Кэширование фрагментов необработанного dataset поддерживается, когда эти драйверы используются в режиме read-only.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfapl.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2156)

  Источник: [H5Ppublic.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4238) · [Адаптер LMX: document.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52804) · [H5Ppublic.h:4329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4329) · [Адаптер LMX: document.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52804)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f50acf84cfb5fa73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52975)

  {Режим по умолчанию:} Независимый (\TText{0}) H5Pset_coll_metadata_write() сообщает библиотеке HDF5, следует ли выполнять запись метаданных коллективно (1) или независимо (0).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_coll_metadata_write`](../../docs/core_catalog/bindings/document.lm2#L52975):**

  ```lm2
  document\hdf5\hdf5\H5Pset_coll_metadata_write(input_plist_id input_is_collective)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если выбран коллективный доступ, то при очистке cache метаданных все процессы разделят очищаемые записи cache метаданных поровну между собой и выдадут одну операцию коллективной записи MPI-IO . Это предпочтительный method, если размер метаданных, создаваемых приложением, велик.

  Если выбран независимый доступ, библиотека использует method по умолчанию для ввода-вывода метаданных либо из нулевого процесса, либо независимо от каждого процесса.

  \sa_metadata_ops

  -------------------------------------------------------------------------
  function: H5Pset_coll_metadata_write

  Цель: сообщить библиотеке, будут ли операции записи метаданных выполняться коллективно (1) или нет (0). По умолчанию независима.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5257)

  Источник: [H5Pfapl.c:5246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5246) · [H5Ppublic.h:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5609) · [Адаптер LMX: document.lm2:52952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56270e849418b325).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56767)

  Мотивация

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
  status = H5Pset_elink_file_cache_size(fapl_id, 8);
  ```

  **Форма вызова [`H5Pset_elink_file_cache_size`](../../docs/core_catalog/bindings/document.lm2#L56767):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_file_cache_size(input_plist_id input_efc_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cache открытых файлов по внешним ссылкам удерживает файлы открытыми после доступа к ним по внешней ссылке. Этот cache уменьшает количество открытий таких файлов при неоднократном доступе к внешним ссылкам и может значительно повысить производительность в определенных ситуациях интенсивного использования, а также когда открытие или закрытие низкоуровневого файла обходится дорого.

  H5Pset_elink_file_cache_size() устанавливает количество файлов, которые будут оставаться открытыми в cache открытых файлов по внешней ссылке. H5Pget_elink_file_cache_size() извлекает размер существующего cache; и H5Fclear_elink_file_cache() очищает существующий cache, не закрывая его.

  \fapl_id{plist_id} H5Pset_elink_file_cache_size() определяет количество файлов, которые будут оставаться открытыми в cache открытых файлов внешней ссылки.

  Размер cache открытых файлов по внешней ссылке по умолчанию равен 0 (ноль), что означает, что файлы, к которым осуществляется доступ по внешней ссылке, не остаются открытыми. Установка размера cache в положительное integer включает cache; установка размера обратно на ноль отключает его.

  Если это свойство установлено, файлы помещаются в cache cache открытых файлов по внешней ссылке, когда они открываются по внешней ссылке. Затем файлы остаются открытыми до тех пор, пока они не будут удалены из cache или родительский файл не будет закрыт. Этот параметр свойства может повысить производительность при повторном доступе к внешним ссылкам.

  Когда cache заполнен, файлы будут удалены с использованием схемы, которая использовалась реже всего (LRU); файл, к которому дольше всего не было доступа через родительский файл, будет удален и закрыт, если ничто другое не удерживает этот файл открытым.

  Файлы, открытые по внешним ссылкам, по умолчанию наследуют список свойств доступа к файлам родительского файла и, следовательно, наследуют настройку cache открытых файлов по внешней ссылке родительского файла.

  Когда дочерние файлы содержат собственные внешние ссылки, cache могут формировать граф кэшированных внешних файлов. Закрытие последней внешней ссылки на такой граф будет рекурсивно
  закройте все файлы в графе, даже если циклы присутствуют.
  Пример

  Следующий код устанавливает cache открытых файлов по внешним ссылкам, который будет сохранять открытыми файлы 8, доступные по внешним ссылкам:

  -------------------------------------------------------------------------
  function: H5Pset_elink_file_cache_size

  Назначение: устанавливает количество файлов, открытых по внешним ссылкам из файла, связанного с этим fapl, которые будут оставаться открытыми во внешнем файловом cache этого файла.  Когда достигается максимальное количество файлов, последний использованный файл закрывается (если только он не открыт откуда-то еще).

  с: 1.8.7

  </details>

  **Реализация C:** [H5Pfapl.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2925)

  Источник: [H5Pfapl.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2911) · [H5Ppublic.h:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4470) · [Адаптер LMX: document.lm2:56757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56757)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31a965b1df644b0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L52499)

  H5Pset_file_space_page_size() устанавливает размер страницы файлового пространства fsp_size, используемый при страничной агрегации и страничной буферизации.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space_page_size`](../../docs/core_catalog/bindings/document.lm2#L52499):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_page_size(input_plist_id input_fsp_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  fsp_size имеет минимальный размер 512. Установка значения меньше 512 вернет ошибку. Размер библиотеки по умолчанию для размера страницы файлового пространства, если он не установлен, равен 4096.

  Размер, установленный с помощью этой процедуры, не может быть изменен в течение всего срока существования файла.

  -------------------------------------------------------------------------
  function: H5Pset_file_space_page_size

  Назначение: устанавливает размер страницы файлового пространства для постраничного агрегирования.

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfcpl.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1378)

  Источник: [H5Pfcpl.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1368) · [H5Ppublic.h:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3076) · [Адаптер LMX: document.lm2:52488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f46081bef942e166).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L52442)

  H5Pset_meta_block_size() устанавливает минимальный размер (в byte) выделяемых блоков метаданных, если #H5FD_FEAT_AGGREGATE_METADATA установлен драйвером VFL.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L52442):**

  ```lm2
  document\hdf5\hdf5\H5Pset_meta_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждому блоку необработанных метаданных изначально выделяется заданный размер.
  Конкретные object метаданных (например, заголовки object, локальные heap, B-деревья) затем выделяются из этого блока.

  Значение по умолчанию — 2048 byte, что означает, что библиотека попытается агрегировать метаданные в блоках размером не менее 2 КБ в файле.
  Установка нулевого значения (\TText{0}) с помощью этой function отключит агрегацию метаданных, даже если драйвер VFL попытается использовать стратегию агрегации метаданных.

  Агрегация метаданных уменьшает количество небольших object данных в файле, которые в противном случае потребовались бы для метаданных. Агрегированный блок метаданных обычно записывается за одно действие записи и всегда в виде непрерывного блока, что потенциально значительно повышает производительность библиотеки и приложения.

  -------------------------------------------------------------------------
  function: H5Pset_meta_block_size

  Цель: устанавливает минимальный размер выделения блоков метаданных, когда H5FD_FEAT_AGGREGATE_METADATA устанавливается драйвером VFL.
  Каждому блоку метаданных "raw" выделяется этот размер, а затем из этого блока выделяются определенные фрагменты метаданных (заголовки object, локальные heap, B-деревья и т. д.).

  Значение по умолчанию установлено на 2048 (byte), что указывает на то, что метаданные будут предприняты для объединения в (как минимум) блоки по 2 КБ в файле.  Установка значения 0 с помощью этой function API отключит агрегацию метаданных, даже если драйвер VFL попытается использовать эту стратегию.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2548)

  Источник: [H5Pfapl.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2528) · [H5Ppublic.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5227) · [Адаптер LMX: document.lm2:52431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d8f4b7ecc07da8c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56698)

  H5Pset_metadata_read_attempts() устанавливает количество операций чтения, которые библиотека будет предпринимать при чтении метаданных с контрольной суммой в файле HDF5, открытом с доступом SWMR. При чтении таких метаданных библиотека сравнивает контрольную сумму, вычисленную для только что прочитанных метаданных, с контрольной суммой, хранящейся в фрагменте контрольной суммы. При выполнении операций SWMR над файлом проверка контрольной суммы может завершиться неудачно, если библиотека считывает данные в неатомарной системе.

  **Результат:** \herr_t

  Режимы отказа:
  - Когда пользователь устанавливает количество попыток чтения \TText{0}.
  - Когда список входных свойств не является списком свойств доступа к файлу.
  - Когда библиотека не может установить количество попыток чтения в списке свойств доступа к файлу.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_metadata_read_attempts`](../../docs/core_catalog/bindings/document.lm2#L56698):**

  ```lm2
  document\hdf5\hdf5\H5Pset_metadata_read_attempts(input_plist_id input_attempts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_metadata_read_attempts() устанавливает количество операций чтения, которые библиотека будет предпринимать при чтении метаданных с контрольной суммой в файле HDF5, открытом с доступом SWMR. При чтении таких метаданных библиотека сравнивает контрольную сумму, вычисленную для только что прочитанных метаданных, с контрольной суммой, хранящейся в фрагменте контрольной суммы. При выполнении операций SWMR над файлом проверка контрольной суммы может завершиться неудачно, если библиотека считывает данные в неатомарной системе.

  Чтобы исправить такие ситуации, библиотека будет неоднократно считывать фрагмент метаданных до тех пор, пока проверка не пройдет или, наконец, не произойдет сбой чтения, когда будет достигнуто разрешенное количество попыток.

  Количество попыток чтения, используемых библиотекой, будет зависеть от того, как открывается файл, и от того, устанавливает ли пользователь количество попыток чтения с помощью этой процедуры:

  - Для файла, открытого с доступом SWMR:
  - Если пользователь устанавливает количество попыток \TText{N}, библиотека будет использовать \TText{N}.
  - Если пользователь не задает количество попыток, библиотека будет использовать значение по умолчанию для доступа к SWMR (\TText{100}).
  - Для файла, открытого с доступом, отличным от SWMR, библиотека всегда будет использовать значение по умолчанию для доступа, отличного от SWMR (\TText{1}). Значение, установленное с помощью этой процедуры, не имеет никакого эффекта при доступе, отличном от SWMR.

  Пример: Первый пример иллюстрирует случай установки количества попыток чтения для файла, открытого с доступом SWMR.

  H5Pset_metadata_read_attempts.c SWMR Доступ

  Пример: Второй пример иллюстрирует случай установки количества попыток чтения для файла, открытого с доступом, отличным от SWMR. Значение, установленное в списке свойств доступа к файлу, не имеет никакого эффекта.

  H5Pset_metadata_read_attempts.c доступ, отличный от SWMR

  -------------------------------------------------------------------------
  function: H5Pset_metadata_read_attempts

  Назначение: устанавливает количество попыток чтения в списке свойств доступа к файлу при чтении метаданных с контрольной суммой.
  Количество попыток чтения, установленное с помощью этой процедуры, будет применяться только при открытии файла с доступом SWMR.
  Количество попыток чтения, установленное с помощью этой процедуры, не имеет никакого эффекта при открытии файла с доступом, отличным от SWMR; в этом случае количество попыток чтения всегда будет 1.

  примечание: `Motivation`: В неатомарной системе библиотека может считывать противоречивые метаданные с контрольной суммой при выполнении операций с одной записью/множественным чтением (SWMR) для файла HDF5. При возникновении таких ситуаций библиотека попытается снова прочитать метаданные, чтобы получить согласованные данные. Эта процедура предоставляет средства для установки количества попыток чтения, отличного от значения библиотеки по умолчанию.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4478)

  Источник: [H5Pfapl.c:4462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4462) · [H5Ppublic.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5259) · [Адаптер LMX: document.lm2:56683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2fd311d8a0c0fc72).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L56571)

  H5Pset_page_buffer_size() устанавливает buf_size, максимальный размер страничного buffer в byte. Значение по умолчанию равно нулю, что означает, что буферизация страниц отключена. Когда установлен ненулевой размер buffer страницы, библиотека включит буферизацию страницы, если этот размер больше или равен размеру одной страницы, если стратегия выгружаемого файлового пространства включена с использованием function H5Pset_file_space_strategy() и H5Pset_file_space_page_size().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_page_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L56571):**

  ```lm2
  document\hdf5\hdf5\H5Pset_page_buffer_size(input_plist_id input_buf_size input_min_meta_per input_min_raw_per)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Уровень страничного buffer захватывает все запросы ввода-вывода перед их отправкой на VFD и "caches" на страницах фиксированного размера. Как только общее количество страниц превышает размер страничного buffer, библиотека удаляет страницы из страничного buffer, записывая их в VFD. При закрытии файла страничный buffer очищается, записывая все страницы в файл.

  Если установлен ненулевой размер buffer страницы, а стратегия файлового пространства не настроена на страничную или размер страницы для стратегии файлового пространства больше, чем размер страничного buffer, последующий вызов H5Fcreate() с использованием `plist_id` завершится неудачно.

  argument min_meta_perc и min_raw_perc предназначены для предотвращения вытеснения одним type данных «горячих» страниц другого type, то есть выталкивания их из buffer.  Установка минимального процента для каждого type резервирует часть buffer страницы для этого type, обеспечивая сохранение присутствия в buffer как метаданных, так и необработанных данных.

  К min_meta_perc и min_raw_perc применяются следующие ограничения:
  - Каждый должен быть между 0 и 100 включительно.
  - Их сумма не должна превышать 100, то есть вместе они не могут зарезервировать больше, чем весь страничный buffer.

  -------------------------------------------------------------------------
  function: H5Pset_page_buffer_size

  Цель: Установить максимальный размер буферизации страницы. Это значение должно быть кратно размеру выделения страницы, который необходимо включить; в противном случае создание/открытие файла завершится неудачно.

  Примечание. Начиная с HDF5 1.14.4, , это свойство будет игнорироваться, когда существующий файл открывается, а стратегия файлового пространства, хранящаяся в файле, не выгружается. Раньше это был провал.

  Примечание. Начиная с HDF5 1.14.4, , если файл со стратегией страничного файлового пространства открывается с размером страницы, меньшим, чем размер страницы файла, размер страничного cache будет округлен до размера страницы файла.
  Раньше это был провал.

  function также позволяет установить минимальный процент страниц для метаданных и необработанных данных, чтобы предотвратить вытеснение данных определенного type «горячими» данными другого type.

  Примечание. Начиная с HDF5 2.0.0, , размер страничного buffer по умолчанию (0) может быть переопределен в некоторых обстоятельствах, например, при использовании файлового драйвера ROS3. Чтобы принудительно отключить страничный buffer, вызовите эту function с buf_size, установленным в 0. Чтобы вернуть этот параметр к переопределяемому значению по умолчанию, вызовите эту function с buf_size, установленным в H5F_PAGE_BUFFER_SIZE_DEFAULT. Этот макрос доступен только в HDF5
  2.0.0  и более поздних версиях.

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:5767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5767)

  Источник: [H5Pfapl.c:5755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5755) · [H5Ppublic.h:5741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5741) · [Адаптер LMX: document.lm2:56553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d852bc3692c1f601).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L56067)

  H5Pset_sieve_buf_size() устанавливает `size`, максимальный размер в byte buffer фильтрации данных, который используется файловыми драйверами, способными использовать просеивание данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sieve_buf_size`](../../docs/core_catalog/bindings/document.lm2#L56067):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sieve_buf_size(input_fapl_id input_size)
  ```

  <a id="worked-capi_52d495e1e8af5945"></a>
  **Пример на LMX · `H5Pset_sieve_buf_size`**

  Проверим ответ HDF5 после `H5Pset_sieve_buf_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_sieve_buf_size(fapl_id size)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сетчатый buffer данных используется при выполнении ввода-вывода над dataset в файле. Использование buffer, достаточно большого для хранения нескольких частей считываемого dataset для выбора гиперслоев, значительно повышает производительность.

  Значение по умолчанию установлено на 64 КБ, что указывает на то, что файловый ввод-вывод для чтения и записи необработанных данных будет происходить как минимум в блоках по 64 КБ. Установка значения в ноль (\TText{0}) с помощью этой function API отключит просеивание данных, даже если драйвер VFL попытается использовать эту стратегию.

  Внутри библиотека проверяет размеры storage dataset в файле. Он выбирает меньший из размеров из свойства доступа к файлу и размера dataset, чтобы выделить ситовидный buffer для dataset, чтобы сэкономить использование memory.

  1.6.0 parameter `size` изменен с type \TText{hsize_t} на \TText{size_t}.

  -------------------------------------------------------------------------
  function: H5Pset_sieve_buf_size

  Назначение: устанавливает максимальный размер buffer фильтрации данных, используемого для файловых драйверов, которые способны использовать фильтрацию данных.  Сетчатый buffer данных используется при выполнении ввода-вывода над dataset в файле.  Использование buffer, достаточно большого для хранения нескольких частей считываемого dataset для выбора гиперслоев, значительно повышает производительность.

  Значение по умолчанию установлено на 64 КБ, что означает, что файловый ввод-вывод для чтения и записи необработанных данных будет происходить как минимум в блоках по 64 КБ.
  Установка значения 0 с помощью этой function API отключит просеивание данных, даже если драйвер VFL попытается использовать эту стратегию.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pfapl.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2619)

  Источник: [H5Pfapl.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2599) · [H5Ppublic.h:5398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5398) · [Адаптер LMX: document.lm2:56056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56056)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_52d495e1e8af5945).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Создание объектов и разрешение имён

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `lapl_id`, `dcpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `crt_order_flags`, `max_compact`, `min_dense`, `prefix`, `encoding`, `copy_options`, `crt_intmd`, `nlinks` | Порядок создания, переход между компактным/плотным хранением, кодировка имён и правила разрешения ссылок/копирования. |

- [`document\hdf5\H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55683)

  H5Pget_attr_creation_order() извлекает настройки для отслеживания и индексации порядка создания атрибутов object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55683):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id — это список свойств создания object (`ocpl`), поскольку он может быть идентификатором списка свойств создания dataset или группы. Термин `ocpl` используется, когда могут быть задействованы разные type object.

  crt_order_flags возвращает flag со следующим значением:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Порядок создания атрибутов отслеживается, но не обязательно индексируется. </td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED </td>
  <td>Порядок создания атрибутов индексируется (требуется
  #H5P_CRT_ORDER_TRACKED).</td>
  </tr>
  </table>

  Если `crt_order_flags` возвращается со значением 0 (ноль), порядок создания атрибута не отслеживается и не индексируется.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-323)

  Источник: [H5Ppublic.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1997) · [Адаптер LMX: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55673) · [H5Ppublic.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2038) · [Адаптер LMX: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cad4aabc935e783c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55931)

  H5Pget_attr_phase_change() извлекает пороговые значения для хранения атрибутов object. Эти пороговые значения определяют точку, в которой storage атрибутов меняется с компактного (т. е. хранения в заголовке object) на плотное (т. е. storage в heap и индексируется с помощью B-дерева).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55931):**

  ```lm2
  document\hdf5\hdf5\H5Pget_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В общем случае атрибуты изначально хранятся в компактном storage. Когда количество атрибутов превышает `max_compact`, storage атрибутов переключается на плотное storage. Если впоследствии количество атрибутов падает ниже `min_dense`, атрибуты возвращаются в компактное storage.

  Если для `max_compact` установлено значение 0 (ноль), всегда используется плотное storage.

  plist_id — это список свойств создания object (`ocpl`), поскольку он может быть идентификатором списка свойств создания dataset или группы.
  Термин `ocpl` используется, когда могут быть задействованы разные type object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-240)

  Источник: [H5Ppublic.h:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2039) · [Адаптер LMX: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55919) · [H5Ppublic.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2074) · [Адаптер LMX: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35900957fe045240).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53917)

  H5Pget_char_encoding() извлекает кодировку символов, используемую для кодирования имен ссылок или атрибутов, созданных с помощью списка свойств `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L53917):**

  ```lm2
  document\hdf5\hdf5\H5Pget_char_encoding(input_plist_id input_encoding)
  ```

  <a id="worked-capi_4479170c81290d30"></a>
  **Пример на LMX · `H5Pget_char_encoding`**

  Проверим ответ HDF5 после `H5Pget_char_encoding`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_char_encoding(plist_id encoding)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для `encoding` определены в H5Tpublic.h и включают следующее:

  Примечание. H5Pget_char_encoding() извлекает набор символов, используемый для ссылки или имени атрибута HDF5, а H5Tget_cset() извлекает набор символов, используемый в символьном или строковом datatype.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pstrcpl.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=ru#line-170)

  Источник: [H5Ppublic.h:9282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9282) · [Адаптер LMX: document.lm2:53907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53907) · [H5Ppublic.h:9310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9310) · [Адаптер LMX: document.lm2:53907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53907)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4479170c81290d30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L55654)

  H5Pget_copy_object() извлекает свойства, указанные в настоящий момент в списке свойств копии object `plist_id`, который будет вызываться при создании новой копии существующего object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_copy_object`](../../docs/core_catalog/bindings/document.lm2#L55654):**

  ```lm2
  document\hdf5\hdf5\H5Pget_copy_object(input_plist_id input_copy_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  copy_options — это битовая карта, указывающая flag или свойства, управляющие копированием object, которые установлены в списке свойств `plist_id.`.

  Доступные flag описаны в H5Pset_copy_object().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpypl.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-641)

  Источник: [H5Ppublic.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9876) · [Адаптер LMX: document.lm2:55644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55644) · [H5Ppublic.h:9900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9900) · [Адаптер LMX: document.lm2:55644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55644)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_32680744179f8e68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L55669)

  H5Pget_create_intermediate_group() определяет, установлен ли список свойств создания ссылок `plist_id`, позволяющий function, создающим object в группах, отличных от текущей рабочей группы, создавать промежуточные группы, которые могут отсутствовать на пути нового или перемещаемого object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L55669):**

  ```lm2
  document\hdf5\hdf5\H5Pget_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это свойство используется function, которые создают object или перемещают object в группу, отличную от текущей рабочей группы. H5Gcreate_anon() и H5Lmove() являются примерами таких function.

  Если `crt_intmd` положителен, будут созданы отсутствующие промежуточные группы; если `crt_intmd` неположителен, отсутствующие промежуточные группы создаваться не будут.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plcpl.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=ru#line-167)

  Источник: [H5Ppublic.h:8868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8868) · [Адаптер LMX: document.lm2:55658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55658) · [H5Ppublic.h:8898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8898) · [Адаптер LMX: document.lm2:55658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55658)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69db0afe4261b570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54897)

  H5Pget_dset_no_attrs_hint() извлекает параметр подсказки <i>no dataset Attributes</i> для списка свойств создания dataset. `dcpl_id.` Этот параметр используется для информирования библиотеки о необходимости создания минимизированных заголовков object dataset, если это значение истинно. Значение параметра возвращается в виде минимизации boolean pointer.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54897):**

  ```lm2
  document\hdf5\hdf5\H5Pget_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.5

  </details>

  **Реализация C:** [H5Pdcpl.c:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3625)

  Источник: [H5Ppublic.h:6016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6016) · [Адаптер LMX: document.lm2:54885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54885) · [H5Ppublic.h:6038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6038) · [Адаптер LMX: document.lm2:54885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54885)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17446faf8bde9e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L54158)

  H5Pget_efile_prefix() извлекает префикс пути к файловой системе для поиска внешних файлов, связанных с dataset, использующим внешнее storage. Это будет значение, установленное с помощью H5Pset_efile_prefix() или значение по умолчанию библиотеки HDF5.

  **Результат:** Возвращает размер `prefix`, а string префикса будет сохранена в `prefix` в случае успеха.
  В противном случае возвращается отрицательное значение, и содержимое `prefix` будет неопределенным.

  **Форма вызова [`H5Pget_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L54158):**

  ```lm2
  document\hdf5\hdf5\H5Pget_efile_prefix(input_dapl_id input_prefix input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `size` — это размер префикса в byte, включая терминатор NULL. Если размер неизвестен, предварительный вызов H5Pget_elink_prefix() с префиксом pointer, установленным в NULL, вернет размер префикса без терминатора NULL.

  buffer `prefix` должен быть выделен вызывающей стороной. В вызове, который получает фактический префикс, этот buffer должен иметь размер, указанный в `size.`.

  Примечание. См. H5Pset_efile_prefix() для более полного описания поведения местоположения файла и примечаний по использованию переменной среды HDF5_EXTFILE_PREFIX.

  с: 1.8.17

  </details>

  **Реализация C:** [H5Pdapl.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1434)

  Источник: [H5Ppublic.h:7375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7375) · [Адаптер LMX: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54143) · [H5Ppublic.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7414) · [Адаптер LMX: document.lm2:54143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54143)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e800c65401e263f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55626)

  H5Pget_elink_acc_flags() извлекает flag доступа к файлу, используемый для открытия целевого файла внешней ссылки, из указанного списка свойств доступа к ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L55626):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_acc_flags(input_lapl_id input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для `flags` включают:
  #H5F_ACC_RDWR — файлы, открытые по внешним ссылкам, будут открываться с доступом на запись.
  #H5F_ACC_RDONLY — файлы, открытые по внешним ссылкам, будут открываться с доступом read-only.
  #H5F_ACC_DEFAULT — файлы, открытые по внешним ссылкам, будут открываться с тем же flag доступа, что и родительский файл.

  Возвращаемое значение, если оно не #H5F_ACC_DEFAULT, переопределит flag доступа по умолчанию, который является flag доступа, используемым для открытия родительского файла.

  Пример использования:
  Следующий код извлекает настройки flag доступа к внешней ссылке из списка свойств доступа к ссылке `lapl_id` в локальную переменную:

  без знака acc_flags; статус = H5Pget_elink_acc_flags(lapl_id, &acc_flags);

  с: 1.8.3

  </details>

  **Реализация C:** [H5Plapl.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1099)

  Источник: [H5Ppublic.h:9353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9353) · [Адаптер LMX: document.lm2:55616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55616) · [H5Ppublic.h:9393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9393) · [Адаптер LMX: document.lm2:55616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb4f449090c3b624).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53774)

  H5Pget_elink_cb() извлекает определяемую пользователем callback обхода внешней ссылки, определенную в указанном списке свойств доступа к ссылке.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L53774):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_cb(input_lapl_id input_func input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback может настроить список свойств доступа к файлу и flag доступа к файлу, которые будут использоваться при открытии файла по внешней ссылке. callback будет выполнен библиотекой HDF5 непосредственно перед открытием целевого файла.

  Режимы сбоя: H5Pget_elink_cb() завершится ошибкой, если идентификатор списка свойств доступа к ссылке `lapl_id` недействителен.

  Недопустимый pointer function или pointer данных, `func` или op_data соответственно, может вызвать ошибку сегментации или недопустимый доступ к memory.

  Пример использования: Следующий код извлекает настройки callback внешней ссылки из списка свойств доступа к ссылке lapl_id в локальные переменные:

  H5L_elink_traverse_t elink_callback_func;
  void *elink_callback_udata;
  статус = H5Pget_elink_cb (lapl_id, &elink_callback_func, &elink_callback_udata);

  с: 1.8.3

  </details>

  **Реализация C:** [H5Plapl.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1171)

  Источник: [H5Ppublic.h:9394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9394) · [Адаптер LMX: document.lm2:53762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53762) · [H5Ppublic.h:9436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9436) · [Адаптер LMX: document.lm2:53762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53762)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fd05ed523443128c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L54298)

  H5Pget_elink_prefix() извлекает префикс, примененный к пути любых пройденных внешних ссылок.

  **Результат:** В случае успеха возвращает неотрицательное значение, указывающее размер префикса в byte без терминатора NULL; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Pget_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L54298):**

  ```lm2
  document\hdf5\hdf5\H5Pget_elink_prefix(input_plist_id input_prefix input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При прохождении внешней ссылки префикс извлекается из списка свойств доступа к ссылке `plist_id`, возвращается в выделенном пользователем buffer, на который указывает `prefix`, и добавляется к имени файла, хранящемуся во внешней ссылке.

  Размер префикса в byte, включая терминатор NULL, указывается в `size.`. Если размер неизвестен, предварительный вызов H5Pget_elink_prefix() с pointer `prefix`, установленным в NULL, вернет размер префикса без терминатора NULL.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plapl.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-956)

  Источник: [H5Ppublic.h:9460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9460) · [Адаптер LMX: document.lm2:54286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54286) · [H5Ppublic.h:9490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9490) · [Адаптер LMX: document.lm2:54286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e0c6fa1856b0eeab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55899)

  H5Pget_est_link_info() извлекает две настройки из списка свойств создания группы `plist_id`: предполагаемое количество ссылок, которые, как ожидается, будут вставлены в группу, созданную с помощью списка свойств, и предполагаемую среднюю длину этих имен ссылок.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L55899):**

  ```lm2
  document\hdf5\hdf5\H5Pget_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагаемое количество ссылок возвращается в формате `est_num_entries.`. Предел для `est_num_entries` составляет 64 K.

  Предполагаемая средняя длина ожидаемых имен ссылок возвращается в формате `est_name_len.`. Предел для `est_name_len` — 64 K.

  См. `H5G` для обсуждения доступных type групповых structure HDF5.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-372)

  Источник: [H5Ppublic.h:8920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8920) · [Адаптер LMX: document.lm2:55886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55886) · [H5Ppublic.h:8949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8949) · [Адаптер LMX: document.lm2:55886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55886)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca03412fda38390a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55692)

  H5Pget_link_creation_order() запрашивает список свойств создания группы или файла, `plist_id`, и возвращает flag, указывающий, отслеживается и/или индексируется ли порядок создания ссылок в группе.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L55692):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. H5Pset_link_creation_order() для получения списка допустимых flag порядка создания, переданных в `crt_order_flags`, и их значений.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-454)

  Источник: [H5Ppublic.h:8951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8951) · [Адаптер LMX: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55673) · [H5Ppublic.h:8974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8974) · [Адаптер LMX: document.lm2:55673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29c07613c78c3194).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55941)

  H5Pget_link_phase_change() запрашивает максимальное количество записей для компактной группы и минимальное количество ссылок, необходимое перед преобразованием группы в плотную форму.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55941):**

  ```lm2
  document\hdf5\hdf5\H5Pget_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В компактном format ссылки хранятся в виде сообщений в заголовке группы. В плотном format ссылки хранятся во фрактальной heap и индексируются B-деревом версии 2.

  max_compact — максимальное количество ссылок, которое можно сохранить в виде сообщений заголовка в заголовке группы перед преобразованием группы в плотный format. Группы, имеющие компактный format и превышающие это количество ссылок, автоматически преобразуются в плотный format.

  min_dense — минимальное количество ссылок для хранения в плотном format. Группы, имеющие плотный format и в которых количество ссылок меньше этого числа, автоматически преобразуются обратно в компактный format.

  В компактном format ссылки хранятся в виде сообщений в заголовке группы. В плотном format ссылки хранятся во фрактальной heap и индексируются B-деревом версии 2.

  См. H5Pset_link_phase_change() для обсуждения традиционного, компактного и плотного группового storage.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-276)

  Источник: [H5Ppublic.h:8975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8975) · [Адаптер LMX: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55919) · [H5Ppublic.h:9016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9016) · [Адаптер LMX: document.lm2:55919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7f5d92168856da3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55360)

  H5Pget_nlinks() извлекает максимальное разрешенное количество программных или пользовательских обходов ссылок, `nlinks`, прежде чем библиотека предположит, что она нашла цикл, и прервет обход. Это значение извлекается из списка свойств доступа к ссылке plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_nlinks`](../../docs/core_catalog/bindings/document.lm2#L55360):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nlinks(input_plist_id input_nlinks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ограничение на количество программных или определяемых пользователем обходов ссылок предназначено для прекращения обхода ссылок, если одна или несколько ссылок образуют цикл. Пользовательский контроль обеспечивается, поскольку некоторые файлы могут иметь законные пути, состоящие из большого количества программных или определяемых пользователем ссылок. Это свойство можно использовать, чтобы разрешить обход любого количества ссылок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plapl.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-889)

  Источник: [H5Ppublic.h:9491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9491) · [Адаптер LMX: document.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55349) · [H5Ppublic.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9517) · [Адаптер LMX: document.lm2:55349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56cead3c54be6533).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L53658)

  H5Pget_object_flush_cb() получает определяемую пользователем callback, которая установлена в списке свойств доступа к файлу fapl_id и хранится в parameter `func.`. callback вызывается всякий раз, когда в файле происходит очистка object. Эта процедура также получает пользовательские входные данные, которые передаются в callback в parameter udata.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L53658):**

  ```lm2
  document\hdf5\hdf5\H5Pget_object_flush_cb(input_plist_id input_func input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример

  Пример ниже иллюстрирует использование этой процедуры для получения значений свойств сброса object.

  H5Pget_object_flush_cb.c

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4590)

  Источник: [H5Ppublic.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4068) · [Адаптер LMX: document.lm2:53645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53645) · [H5Ppublic.h:4097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4097) · [Адаптер LMX: document.lm2:53645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53645)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9aebb393ab673dec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56743)

  H5Pset_attr_creation_order() устанавливает flag для отслеживания и индексации порядка создания атрибутов object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_attr_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56743):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id — это идентификатор списка свойств создания dataset или группы.

  crt_order_flags содержит flag со следующим значением:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Порядок создания атрибутов отслеживается, но не обязательно индексируется. </td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED </td>
  <td>Порядок создания атрибутов индексируется (требуется
  #H5P_CRT_ORDER_TRACKED).</td>
  </tr>
  </table>

  По умолчанию порядок создания атрибутов не отслеживается и не индексируется.

  H5Pset_attr_creation_order() можно использовать для установки отслеживания порядка создания атрибутов или для установки отслеживания и индексации порядка создания атрибутов.

  -------------------------------------------------------------------------
  function: H5Pset_attr_creation_order

  Цель: Установить flag порядка создания атрибутов object.

  Примечание. Если необходимо построить index порядка создания, его необходимо указать в списке свойств создания object. HDF5 в настоящее время не предоставляет механизма для включения отслеживания порядка создания атрибутов во время создания object и построения index позже.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-275)

  Источник: [H5Pocpl.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-265) · [H5Ppublic.h:2349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2349) · [Адаптер LMX: document.lm2:56732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_826f98536e523e06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57288)

  H5Pset_attr_phase_change() устанавливает пороговые значения для хранения атрибутов object. Эти пороговые значения определяют точку, в которой storage атрибутов меняется с компактного (т. е. хранения в заголовке object) на плотное (т. е. storage в heap и индексируется с помощью B-дерева).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_attr_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57288):**

  ```lm2
  document\hdf5\hdf5\H5Pset_attr_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В общем случае атрибуты изначально хранятся в компактном storage. Когда количество атрибутов превышает `max_compact`, storage атрибутов переключается на плотное storage. Если впоследствии количество атрибутов падает ниже `min_dense`, атрибуты возвращаются в компактное storage.

  Если для `max_compact` установлено значение 0 (ноль), всегда используется плотное storage.  `min_dense` должен быть установлен в 0 (ноль), когда `max_compact` равен 0 (ноль).

  plist_id — это идентификатор списка свойств создания dataset или группы.

  -------------------------------------------------------------------------
  function: H5Pset_attr_phase_change

  Цель: Устанавливает значения отсечения для index, хранящих атрибуты в заголовках object для этого файла.  Если в заголовке object содержится более max_compact атрибутов, атрибуты будут перемещены в heap и проиндексированы с помощью B-дерева.
  Аналогично, заголовок object, содержащий меньше атрибутов min_dense, будет преобразован обратно для хранения атрибутов непосредственно в заголовке object.

  Если max_compact равен нулю, атрибуты этого object никогда не будут храниться в заголовке object, а всегда будут храниться в heap.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-201)

  Источник: [H5Pocpl.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-181) · [H5Ppublic.h:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2399) · [Адаптер LMX: document.lm2:57274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c757ac765130168b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L47487)

  H5Pset_char_encoding() устанавливает кодировку символов, используемую для имен ссылок (которые предоставляют имена, по которым ссылаются object) или атрибутов, созданных с помощью списка свойств plist_id.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_char_encoding`](../../docs/core_catalog/bindings/document.lm2#L47487):**

  ```lm2
  document\hdf5\hdf5\H5Pset_char_encoding(input_plist_id input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для кодирования включают следующее:

  Например, если набор символов для списка свойств plist_id установлен на #H5T_CSET_UTF8, имена ссылок, указывающие на object, созданные с помощью списка свойств создания ссылок plist_id, будут закодированы с использованием набора символов UTF-8 .
  Аналогичным образом, имена атрибутов, созданных с помощью списка свойств создания атрибутов `plist_id`, будут закодированы как UTF-8.

  ASCII , а UTF-8 Unicode — единственные поддерживаемые в настоящее время кодировки символов. Расширенные кодировки ASCII (например, ISO 8859) a не поддерживаются. Эта политика кодирования не поддерживается библиотекой HDF5. Использование кодировок, отличных от ASCII и UTF-8 , может привести к проблемам совместимости и удобства использования.

  -------------------------------------------------------------------------
  function: H5Pset_char_encoding

  Назначение: Устанавливает кодировку символов string.

  Примечание. H5Pset_char_encoding() устанавливает набор символов, используемый для ссылки или имени атрибута HDF5, а H5Tset_cset() устанавливает набор символов, используемый в символьном или строковом datatype.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pstrcpl.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=ru#line-137)

  Источник: [H5Pstrcpl.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pstrcpl.c&lang=ru#line-127) · [H5Ppublic.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9311) · [Адаптер LMX: document.lm2:47476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e9cca01ad5b3eba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56713)

  H5Pset_copy_object() устанавливает свойства в списке свойств копии object. `plist_id.` При копировании существующего object этот список свойств будет определять способ создания новой копии.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_copy_object`](../../docs/core_catalog/bindings/document.lm2#L56713):**

  ```lm2
  document\hdf5\hdf5\H5Pset_copy_object(input_plist_id input_copy_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие flag доступны для использования в списке свойств копии object:

  <table>
  <tr>
  <td>#H5O_COPY_SHALLOW_HIERARCHY_FLAG</td>
  <td>Копировать только непосредственных member группы. Поведение по умолчанию, без flag: рекурсивно копировать все object в группе и ниже. </td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_SOFT_LINK_FLAG</td>
  <td>Развертывание программных ссылок в новые object. Поведение по умолчанию, без flag: копировать программные ссылки по мере их появления. are.</td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_EXT_LINK_FLAG</td>
  <td>Развернуть внешнюю ссылку на новые object. Поведение по умолчанию, без flag: Копировать внешние ссылки как они есть. </td>
  </tr>
  <tr>
  <td>#H5O_COPY_EXPAND_REFERENCE_FLAG</td>
  <td>Копировать object, на которые указывают ссылки, и обновлять ссылочные значения в файле назначения. Поведение по умолчанию, без flag: Установить ссылочные значения в файле назначения на ноль. (0)</td>
  </tr>
  <tr>
  <td>#H5O_COPY_WITHOUT_ATTR_FLAG</td>
  <td>Копировать object без копирования атрибутов. Поведение по умолчанию, без flag: Копировать object со всеми его атрибутами. </td>
  </tr>
  <tr>
  <td>#H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG</td>
  <td>. Используйте соответствующий зафиксированный datatype в конечном файле при копировании зафиксированного datatype, dataset с зафиксированным datatype или object с атрибутом зафиксированного datatype. Поведение по умолчанию без flag:

  Зафиксированный datatype в источнике будет скопирован в место назначения как зафиксированный datatype.
  Если dataset в источнике использует зафиксированный datatype или object в источнике имеет атрибут зафиксированного datatype, этот зафиксированный datatype будет записан в пункт назначения как анонимный зафиксированный datatype.
  При копировании в одной операции H5Ocopy() object, которые имеют общий зафиксированный datatype в источнике, будут использовать анонимный зафиксированный datatype в целевой копии. Однако последующие операции H5Ocopy() не будут знать о предыдущих анонимных зафиксированных datatype и создадут новые.

  См. также раздел «См. также» ниже для function, связанных с использованием этого flag. </td>
  </tr>
  </table>

  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  1.8.9 #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG добавлен в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Pset_copy_object

  Цель: установка свойств при копировании object (группы, dataset и datatype) из одного места в другое.

  Использование: H5Pset_copy_group(plist_id, cpy_option)
  hid_t plist_id;			IN: Список свойств для копирования object без знака cpy_option; 		IN: Параметры для копирования object, например H5O_COPY_SHALLOW_HIERARCHY_FLAG -- Копировать только непосредственные элементы H5O_COPY_EXPAND_SOFT_LINK_FLAG -- Развернуть программные ссылки в новые object/ H5O_COPY_EXPAND_EXT_LINK_FLAG -- Развернуть внешние ссылки в новые object H5O_COPY_EXPAND_REFERENCE_FLAG -- Копировать object, на которые указывает ссылки H5O_COPY_WITHOUT_ATTR_FLAG -- Копировать object без копирования атрибутов

  см.:
  function и callback, используемые для настройки поведения копирования зафиксированного datatype:
  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpypl.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-607)

  Источник: [H5Pocpypl.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-587) · [H5Ppublic.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9939) · [Адаптер LMX: document.lm2:56702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56702)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24936e715718d598).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56728)

  H5Pset_create_intermediate_group()

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_create_intermediate_group`](../../docs/core_catalog/bindings/document.lm2#L56728):**

  ```lm2
  document\hdf5\hdf5\H5Pset_create_intermediate_group(input_plist_id input_crt_intmd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_create_intermediate_group

  Цель: установить crt_intmd_group так, чтобы H5Lcreate_*, H5Olink и т.д.
  создаст недостающие группы по заданному пути "name"

  Примечание. XXX: это свойство действительно должно быть свойством доступа. -QAK

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plcpl.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=ru#line-136)

  Источник: [H5Plcpl.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plcpl.c&lang=ru#line-123) · [H5Ppublic.h:8899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8899) · [Адаптер LMX: document.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6ed654b45ae8bd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52850)

  H5Pset_dset_no_attrs_hint() устанавливает настройку подсказки об отсутствии атрибутов dataset для списка свойств создания dataset. `dcpl_id.` Заголовки object, созданные с помощью списка свойств создания dataset dcpl_id, будут минимизированы, если для boolean flag `minimize` установлено значение true. Установив для `minimize` значение true, библиотека ожидает, что в dataset не будут добавлены никакие атрибуты. Атрибуты можно добавлять, но они добавляются с сообщением продолжения, что может снизить производительность.

  **Результат:** \herr_t

  Сбой: отрицательное значение (FAIL)
  Успех: неотрицательное значение (SUCCEED).

  -----------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52850):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dset_no_attrs_hint(input_dcpl_id input_minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот параметр взаимодействует с H5Fset_dset_no_attrs_hint(): если для любого из них установлено значение true, заголовок object созданного dataset будет свернут.

  -----------------------------------------------------------------------------
  function: H5Pset_dset_no_attrs_hint

  Цель:

  Настройте dcpl так, чтобы минимизировать (или явно не минимизировать) заголовки object dataset при создании.

  с: 1.10.5

  </details>

  **Реализация C:** [H5Pdcpl.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3665)

  Источник: [H5Pdcpl.c:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-3649) · [H5Ppublic.h:6535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6535) · [Адаптер LMX: document.lm2:52837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52837)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0375ce4d97f2c832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L48066)

  H5Pset_efile_prefix() устанавливает префикс, используемый для поиска файлов необработанных данных для dataset, использующего внешнее storage. Этот префикс может указывать либо абсолютный, либо относительный путь к внешним файлам.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_efile_prefix`](../../docs/core_catalog/bindings/document.lm2#L48066):**

  ```lm2
  document\hdf5\hdf5\H5Pset_efile_prefix(input_dapl_id input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_efile_prefix() используется вместе с H5Pset_external() для управления поведением библиотеки HDF5 при поиске файлов необработанных данных, связанных с dataset, использующим внешнее storage:

  По умолчанию библиотека выполняет поиск файлов необработанных данных внешнего storage dataset в текущем рабочем каталоге программы.
  Если для префикса задан абсолютный путь, в целевом каталоге будет выполняться поиск файлов необработанных данных внешнего storage dataset.
  Если для префикса задан относительный путь, в целевом каталоге относительно текущего рабочего каталога будет выполняться поиск файлов необработанных данных внешнего storage dataset.
  Если для префикса задан относительный путь, который начинается со специального token ${ORIGIN}, в этом каталоге относительно файла HDF5, содержащего dataset, будет выполняться поиск файлов необработанных данных внешнего storage dataset.

  Переменную среды HDF5_EXTFILE_PREFIX можно использовать для переопределения вышеуказанного поведения (переменная среды заменяет вызов API). Установка переменной в string пути и вызов H5Dcreate() или H5Dopen() эквивалентны вызову H5Pset_efile_prefix() и вызову той же function создания или открытия. Переменная среды проверяется во время действия создания или открытия и копируется, чтобы ее можно было безопасно изменить после вызова H5Dcreate() или H5Dopen().

  Вызов H5Pset_efile_prefix() с `prefix`, установленным в NULL или пустой string, возвращает путь поиска к значению по умолчанию. Результат будет таким же, как если бы H5Pset_efile_prefix() никогда не вызывался.

  -------------------------------------------------------------------------
  function: H5Pset_efile_prefix

  Цель: Установить префикс, который будет использоваться для любых внешних файлов.

  Если префикс начинается с ${ORIGIN}, он будет заменен абсолютным путем к каталогу файла HDF5, содержащего dataset.

  Если префикс — ".", префикс применяться не будет.

  Это свойство может быть перезаписано переменной среды HDF5_EXTFILE_PREFIX.

  Примечание. Если префикс внешнего файла не является абсолютным путем и файл HDF5 перемещен, файлы внешнего storage также необходимо будет переместить, чтобы к ним можно было получить доступ в новом месте.

  Примечание. Как указано выше, использование переменной среды HDF5_EXTFILE_PREFIX переопределяет любые настройки списка свойств.
  H5Pset_efile_prefix() и H5Pget_efile_prefix(), являющиеся function свойств, устанавливают и извлекают только настройки списка свойств; они не знают о переменной среды.

  Примечание. В Windows префикс должен быть string ASCII, поскольку function ввода-вывода стандартной библиотеки C Windows не могут обрабатывать имена файлов UTF-8 .

  с: 1.8.17

  </details>

  **Реализация C:** [H5Pdapl.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1404)

  Источник: [H5Pdapl.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1386) · [H5Ppublic.h:7692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7692) · [Адаптер LMX: document.lm2:48054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_70f7dedc6ba6e676).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L56664)

  H5Pset_elink_acc_flags() указывает flag доступа к файлу, который будет использоваться для открытия целевого файла по внешней ссылке. Это обеспечивает доступ read-only к файлам, доступ к которым осуществляется по внешней ссылке в файле, открытом с доступом для записи, или наоборот.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_acc_flags`](../../docs/core_catalog/bindings/document.lm2#L56664):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_acc_flags(input_lapl_id input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для `flags` включают:
  #H5F_ACC_RDWR — файлы, открытые по внешним ссылкам, открываются с доступом на запись.
  #H5F_ACC_RDONLY — файлы, открытые по внешним ссылкам, открываются с доступом read-only.
  #H5F_ACC_DEFAULT — удаляет любую настройку flag доступа к файлу внешней ссылки из `lapl_id`, в результате чего настройка flag доступа к файлу берется из родительского файла.

  Библиотека обычно использует flag доступа к файлу, используемый для открытия родительского файла, в качестве flag доступа к файлу для целевого файла. Эта function предоставляет способ переопределить это поведение.
  callback обхода внешней ссылки, установленная H5Pset_elink_cb(), может переопределить настройку H5Pset_elink_acc_flags().

  Мотивация: H5Pset_elink_acc_flags() используется для настройки flag доступа к файлу, используемого для открытия файлов, доступных по внешним ссылкам.
  Это может быть полезно, например, для предотвращения изменения файлов, доступных по внешней ссылке. В противном случае целевой файл открывается с тем flag, который использовался для открытия родительского файла.

  Пример использования: Следующий код устанавливает список свойств доступа по ссылке `lapl_id` для открытия целевых файлов внешней ссылки с доступом read-only:

  статус = H5Pset_elink_acc_flags(lapl_id, H5F_ACC_RDONLY);

  -------------------------------------------------------------------------
  function: H5Pset_elink_acc_flags

  Назначение: устанавливает flag доступа к файлу, которые будут использоваться при переходе по внешней ссылке.  Это должен быть либо H5F_ACC_RDONLY, либо H5F_ACC_RDWR, либо H5F_ACC_DEFAULT, чтобы сбросить значение.

  с: 1.8.3

  </details>

  **Реализация C:** [H5Plapl.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1063)

  Источник: [H5Plapl.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1051) · [H5Ppublic.h:9518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9518) · [Адаптер LMX: document.lm2:56652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56652)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6fb2b132569d5c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L47165)

  H5Pset_elink_cb() устанавливает пользовательскую callback обхода внешней ссылки в списке свойств доступа к ссылке. `lapl_id.` callback `func` должна соответствовать прототипу, указанному в #H5L_elink_traverse_t.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_cb`](../../docs/core_catalog/bindings/document.lm2#L47165):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_cb(input_lapl_id input_func input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback может настроить список свойств доступа к файлу и flag доступа к файлу, которые будут использоваться при открытии файла по внешней ссылке. callback будет выполнен библиотекой HDF5 непосредственно перед открытием целевого файла.

  callback будет выполнен после применения списка свойств доступа к файлу, установленного H5Pset_elink_fapl(), и flag доступа к файлу, установленного H5Pset_elink_acc_flags(), поэтому изменения, сделанные этой callback, будут иметь приоритет.

  -------------------------------------------------------------------------
  function: H5Pset_elink_cb

  Назначение: устанавливает flag доступа к файлу, которые будут использоваться при переходе по внешней ссылке.  Это должен быть либо H5F_ACC_RDONLY, либо H5F_ACC_RDWR.

  Внимание: настройка свойства степени закрытия файла (H5Pset_fclose_degree()) в этой callback или связанный список свойств будут игнорироваться. Файл, открытый посредством перехода по внешней ссылке, всегда открывается с настройкой свойства степени слабого закрытия файла #H5F_CLOSE_WEAK.

  Мотивация: H5Pset_elink_cb() используется для указания callback, которая выполняется библиотекой HDF5 при переходе по внешней ссылке. Это обеспечивает механизм для установки определенных разрешений доступа, изменения списка свойств доступа к файлу, изменения родительского или целевого файла или выполнения любого другого действия, определяемого пользователем. Эта callback используется в ситуациях, когда поведение библиотеки HDF5 по умолчанию не подходит.

  Режимы сбоя: H5Pset_elink_cb() завершится сбоем, если идентификатор списка свойств доступа к ссылке `lapl_id` недействителен или если pointer function `func` равен NULL.

  Недопустимый pointer function `func` приведет к ошибке сегментации или другому сбою при последующей попытке пройти по внешней ссылке.

  Пример использования:
  В этом примере определяется callback, которая печатает имя целевого файла каждый раз при переходе по внешней ссылке, и устанавливает эту callback для `lapl_id.`

  herr_t elink_callback(const char *parent_file_name, const char
  *parent_group_name, const char *child_file_name, const char
  *child_object_name, unsigned *acc_flags, hid_t fapl_id, void *op_data) {
  puts(child_file_name);
  return 0;
  }
  int main(void) {
  hid_t lapl_id = H5Pcreate(H5P_LINK_ACCESS);
  H5Pset_elink_cb(lapl_id, elink_callback, NULL);
  ...
  }

  с: 1.8.3

  </details>

  **Реализация C:** [H5Plapl.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1131)

  Источник: [H5Plapl.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-1119) · [H5Ppublic.h:9567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9567) · [Адаптер LMX: document.lm2:47152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c992818349b2d73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L48392)

  H5Pset_elink_prefix() устанавливает префикс, который будет применяться к пути любых пройденных внешних ссылок. Префикс добавляется к имени файла, хранящемуся во внешней ссылке.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_elink_prefix`](../../docs/core_catalog/bindings/document.lm2#L48392):**

  ```lm2
  document\hdf5\hdf5\H5Pset_elink_prefix(input_plist_id input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Префикс указывается в выделенном пользователем buffer `prefix` и устанавливается в списке свойств доступа к ссылке `plist_id.`. buffer не должен освобождаться до тех пор, пока список свойств не будет закрыт.

  -------------------------------------------------------------------------
  function: H5Pset_elink_prefix

  Цель: установить префикс, который будет применяться к пути любых проходимых внешних ссылок.  Префикс добавляется к имени файла, хранящемуся во внешней ссылке.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plapl.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-923)

  Источник: [H5Plapl.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-911) · [H5Ppublic.h:9660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9660) · [Адаптер LMX: document.lm2:48381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dbf4256a70f0ab19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L57255)

  H5Pset_est_link_info() вставляет два параметра в список свойств создания группы plist_id: предполагаемое количество ссылок, которые, как ожидается, будут вставлены в группу, созданную с помощью списка свойств, и предполагаемую среднюю длину этих имен ссылок.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_est_link_info`](../../docs/core_catalog/bindings/document.lm2#L57255):**

  ```lm2
  document\hdf5\hdf5\H5Pset_est_link_info(input_plist_id input_est_num_entries input_est_name_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагаемое количество ссылок передается в `est_num_entries.`. Предел для `est_num_entries` — 64 K.

  Предполагаемая средняя длина ожидаемых имен ссылок передается в `est_name_len.`. Предел для `est_name_len` — 64 K.

  Значения этих двух parameter умножаются для вычисления начального размера локальной heap (для групп старого стиля, если подсказка о размере локальной heap не задана) или начального размера заголовка object для (компактных групп нового стиля; см. `H5G`). Точная установка этих parameter поможет сократить ненужное использование файлового пространства.

  Если ожидается, что группа будет иметь много ссылок и храниться в плотном format, для максимальной эффективности установите для `est_num_entries` значение 0 (ноль). Это предотвратит создание группы в компактном format.

  См. `H5G` для обсуждения доступных type групповых structure HDF5.

  -------------------------------------------------------------------------
  function: H5Pset_est_link_info

  Цель: установить оценки количества записей и длины каждого имени записи в группе.

  Примечание. В настоящее время оба этих parameter необходимо обновлять одновременно.

  Примечание. EST_NUM_ENTRIES применяется только в том случае, если количество записей меньше, чем количество записей MAX_COMPACT (начиная с H5Pset_link_phase_change).

  Примечание. Придумайте лучшее имя и описание? -QAK

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-323)

  Источник: [H5Pgcpl.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-305) · [H5Ppublic.h:9038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9038) · [Адаптер LMX: document.lm2:57242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_86f657801139e82b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56753)

  H5Pset_link_creation_order() устанавливает flag для отслеживания и индексации ссылок в порядке создания в группах, созданных с помощью списка свойств создания группы (или файла) `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_link_creation_order`](../../docs/core_catalog/bindings/document.lm2#L56753):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_creation_order(input_plist_id input_crt_order_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  crt_order_flags содержит flag со следующим значением:

  <table>
  <tr>
  <td>#H5P_CRT_ORDER_TRACKED</td>
  <td>Порядок создания ссылок отслеживается, но не обязательно индексируется</td>
  </tr>
  <tr>
  <td>#H5P_CRT_ORDER_INDEXED</td>
  <td>Порядок создания ссылок индексируется (требуется
  #H5P_CRT_ORDER_TRACKED)</td>
  </tr>
  </table>

  По умолчанию ссылки отслеживаются и индексируются по имени, а порядок создания ссылок не отслеживается и не индексируется.
  Имя всегда является основным index для ссылок в группе.

  H5Pset_link_creation_order() можно использовать для настройки отслеживания порядка создания ссылок или для установки отслеживания и индексации порядка создания ссылок.

  Если для `crt_order_flags` указано (#H5P_CRT_ORDER_TRACKED | #H5P_CRT_ORDER_INDEXED), то ссылки будут отслеживаться и индексироваться в порядке создания. Порядок создания добавляется в качестве вторичного index и позволяет быстрее выполнять запросы и итерации в зависимости от порядка создания.

  Если для crt_order_flags указан только #H5P_CRT_ORDER_TRACKED, то ссылки будут отслеживаться по порядку создания, но не индексироваться по порядку создания. Запросы и итерации по порядку создания будут работать, но для больших групп они будут выполняться намного медленнее, чем если бы был включен #H5P_CRT_ORDER_INDEXED.

  -------------------------------------------------------------------------
  function: H5Pset_link_creation_order

  Цель: Установить flag порядка создания ссылок в группе.

  Примечание. Если необходимо построить index порядка создания, его необходимо указать в списке свойств создания группы. HDF5 в настоящее время не предоставляет механизма для включения отслеживания порядка создания ссылок во время создания группы и построения index позже.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-411)

  Источник: [H5Pgcpl.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-401) · [H5Ppublic.h:9077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9077) · [Адаптер LMX: document.lm2:56732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f41265b744e3efd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57299)

  H5Pset_link_phase_change() устанавливает максимальное количество записей для компактной группы и минимальное количество ссылок, которое можно разрешить перед преобразованием плотной группы обратно в компактный format.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_link_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57299):**

  ```lm2
  document\hdf5\hdf5\H5Pset_link_phase_change(input_plist_id input_max_compact input_min_dense)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  max_compact — максимальное количество ссылок, которое можно сохранить в виде сообщений заголовка в заголовке группы перед преобразованием группы в плотный format. Группы компактного format, число ссылок в которых превышает это число, автоматически преобразуются в плотный format.

  min_dense — минимальное количество ссылок для хранения в плотном format. Группы плотного format, в которых количество ссылок ниже этого порога, автоматически преобразуются в компактный format.

  -------------------------------------------------------------------------
  function: H5Pset_link_phase_change

  Цель: установить максимальное количество ссылок для хранения "compactly" и минимальное количество ссылок для хранения "densely".  (Они должны перекрываться).

  Примечание. В настоящее время оба этих параметра необходимо обновлять одновременно.

  Примечание. Придумайте лучшее имя и описание! -QAK

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-225)

  Источник: [H5Pgcpl.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-209) · [H5Ppublic.h:9136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9136) · [Адаптер LMX: document.lm2:57274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57274)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e51fdea0ffb51acd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L56083)

  H5Pset_nlinks() устанавливает максимальное разрешенное количество программных или пользовательских обходов ссылок, `nlinks`, прежде чем библиотека предположит, что она нашла цикл, и прервет обход. Это значение установлено в списке свойств доступа по ссылке `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_nlinks`](../../docs/core_catalog/bindings/document.lm2#L56083):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nlinks(input_plist_id input_nlinks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ограничение на количество программных или определяемых пользователем обходов ссылок предназначено для прекращения обхода ссылок, если одна или несколько ссылок образуют цикл. Пользовательский контроль обеспечивается, поскольку некоторые файлы могут иметь законные пути, состоящие из большого количества программных или определяемых пользователем ссылок. Это свойство можно использовать, чтобы разрешить обход любого количества ссылок.

  -------------------------------------------------------------------------
  function: H5Pset_nlinks

  Цель: Установить количество проходов программных ссылок или ссылок UD, разрешенных до того, как библиотека предположит, что она нашла цикл, и прервет обход.

  Ограничение на мягкий обход ссылок или UD предназначено для прекращения обхода ссылок, если одна или несколько ссылок образуют цикл.
  Однако у пользователей может быть файл с законным путем, состоящим из большого количества программных или определяемых пользователем ссылок.
  Это свойство можно использовать, чтобы разрешить обход любого количества ссылок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Plapl.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-853)

  Источник: [H5Plapl.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Plapl.c&lang=ru#line-834) · [H5Ppublic.h:9682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9682) · [Адаптер LMX: document.lm2:56071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_213ddcf2100a0f5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L47008)

  {функция} \op_data_in{udata}

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           typedef herr_t (*H5F_flush_cb_t)(hid_t object_id, void *user_data)
  ```

  **Форма вызова [`H5Pset_object_flush_cb`](../../docs/core_catalog/bindings/document.lm2#L47008):**

  ```lm2
  document\hdf5\hdf5\H5Pset_object_flush_cb(input_plist_id input_func input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_object_flush_cb() устанавливает callback, которая будет вызываться в списке свойств доступа к файлу `plist_id` всякий раз, когда в файле происходит очистка object. object библиотеки являются группа, dataset и зафиксированный datatype.

  callback `func` должна соответствовать прототипу, определенному ниже:

  parameter callback согласно приведенным выше прототипам определяются следующим образом:
  - \TText{object_id} — идентификатор object, который только что был сброшен.
  - \TText{user_data} — определяемые пользователем входные данные для callback.

  Пример: пример ниже иллюстрирует использование этой процедуры для установки callback, которая будет вызываться при очистке object.

  H5Pset_object_flush_cb.c

  -------------------------------------------------------------------------
  function: H5Pset_obj_flush_cb

  Назначение: устанавливает callback для вызова и пользовательские данные, когда в файле происходит очистка object.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4550)

  Источник: [H5Pfapl.c:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4539) · [H5Ppublic.h:5365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5365) · [Адаптер LMX: document.lm2:46996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46996)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e34c9baf36bf234b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Параметры файла и его служебных структур

| Аргументы | Назначение и использование |
| --- | --- |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `strategy`, `threshold`, `page_size`, `persist`, `offset`, `degree`, `low`, `high` | Стратегия свободного места, размеры страниц/адресов и границы версий формата; флаги file locking задают поведение блокировок файла. |

- [`document\hdf5\H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L54566)

  H5Pget_btree_ratios() возвращает коэффициенты разделения B-дерева для списка свойств передачи dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L54566):**

  ```lm2
  document\hdf5\hdf5\H5Pget_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Коэффициенты разделения B-дерева возвращаются через левые argument, отличные от NULL, `middle` и `right`, как установлено function H5Pset_btree_ratios().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1426)

  Источник: [H5Ppublic.h:7864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7864) · [Адаптер LMX: document.lm2:54555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54555) · [H5Ppublic.h:7886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7886) · [Адаптер LMX: document.lm2:54555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54555)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f58c7231eb35978c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L55178)

  H5Pget_core_write_tracking() извлекает информацию о функции отслеживания записи, используемой ядром VFD.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L55178):**

  ```lm2
  document\hdf5\hdf5\H5Pget_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда файл создается или открывается для записи с использованием основного драйвера виртуального файла (VFD) с включенной опцией резервного хранилища, VFD можно настроить на отслеживание изменений в файле и запись только измененных byte. Чтобы избежать большого количества небольших операций записи, изменения можно объединить в страницы заданного пользователем размера. Ядро VFD также известно как memory VFD. Идентификатор драйвера — #H5FD_CORE.

  Примечание. Эта function предназначена только для использования с ядром VFD и должна использоваться после вызова H5Pset_fapl_core(). Использование этой function с любым другим VFD является ошибкой.

  Примечание. Эта function применяется только к операции записи в резервное хранилище, которая обычно происходит при очистке или закрытии файла. Эта function не имеет никакого отношения к parameter приращения, переданному в H5Pset_fapl_core().

  Примечание. Для оптимальной производительности parameter `page_size` должен быть степенью двойки.

  с: 1.8.13

  </details>

  **Реализация C:** [H5FDcore.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-545)

  Источник: [H5Ppublic.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3447) · [Адаптер LMX: document.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55167) · [H5Ppublic.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3485) · [Адаптер LMX: document.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_75b343dd9f8a63bc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54659)

  H5Pget_family_offset() извлекает значение offset из списка свойств доступа к файлу `fapl_id`, чтобы пользовательское приложение могло получить file handle для низкоуровневого доступа к определенному member семейства файлов. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(), см. `VFLTN`).

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_family_offset`](../../docs/core_catalog/bindings/document.lm2#L54659):**

  ```lm2
  document\hdf5\hdf5\H5Pget_family_offset(input_fapl_id input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2043)

  Источник: [H5Ppublic.h:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3628) · [Адаптер LMX: document.lm2:54648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54648) · [H5Ppublic.h:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3648) · [Адаптер LMX: document.lm2:54648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f3ab950d649881c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L53624)

  H5Pget_fclose_degree() возвращает текущую настройку свойства степени закрытия файла `degree` в списке свойств доступа к файлу `fapl_id.` Значение `degree` определяет, насколько агрессивно H5Fclose() обрабатывает object внутри файла, которые остаются открытыми, когда H5Fclose() вызывается для закрытия этого файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L53624):**

  ```lm2
  document\hdf5\hdf5\H5Pget_fclose_degree(input_fapl_id input_degree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2510)

  Источник: [H5Ppublic.h:3649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3649) · [Адаптер LMX: document.lm2:53612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53612) · [H5Ppublic.h:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3669) · [Адаптер LMX: document.lm2:53612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89e9680aa4e9ff11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L55249)

  NULL, \TText{*buf_ptr_ptr} будет содержать pointer на копию исходного изображения, предоставленного при последнем вызове H5Pset_file_image() для предоставленного `fapl_id.`. Если исходное изображение не было установлено, \TText{*buf_ptr_ptr} будет `NULL.` H5Pget_file_image()  позволяет приложению получить копия образа файла, предназначенная для VFD для использования в качестве исходного содержимого файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_image`](../../docs/core_catalog/bindings/document.lm2#L55249):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image(input_fapl_id input_buf_ptr_ptr input_buf_len_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если определены callback образа файла, H5Pget_file_image() будет использовать их при выделении и загрузке buffer для возврата в приложение (см. H5Pset_file_image_callbacks()). Если callback образа файла не определены, function будет использовать `malloc` и \c memcpy. Когда используются `malloc` и `memcpy`, ответственность за удаление возвращенного buffer лежит на вызывающем объекте с помощью вызова \c free.

  Вызывающее приложение несет ответственность за освобождение buffer, адрес которого возвращается в `buf_ptr_ptr.`. Это можно сделать с помощью `free`, если callback образа файла не были установлены (см. H5Pset_file_image_callbacks()), или с помощью соответствующего method, если callback образа файла были установлены.

  H5FD_file_image_callbacks_t, `H5FD_file_image_op_t`,
  H5FIM_UG.

  см.: H5LTopen_file_image(), H5Fget_file_image(), H5Pset_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks(),
   начиная с: 1.8.9

  </details>

  **Реализация C:** [H5Pfapl.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3101)

  Источник: [H5Ppublic.h:3670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3670) · [Адаптер LMX: document.lm2:55230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55230) · [H5Ppublic.h:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3720) · [Адаптер LMX: document.lm2:55230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a074e753b3cbbc0c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53387)

  H5Pget_file_image_callbacks() извлекает набор подпрограмм callback для работы с изображениями файлов, открытыми со списком свойств доступа к файлам fapl_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53387):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback должны быть предварительно установлены с помощью H5Pset_file_image_callbacks() в списке свойств доступа к файлу.

  После успешного возврата H5Pget_file_image_callbacks() field в instance структуры #H5FD_file_image_callbacks_t, на которую указывает `callbacks_ptr`, будут содержать те же значения, которые были переданы в последнем вызове H5Pset_file_image_callbacks() для списка свойств доступа к файлу `fapl_id.`

  H5FD_file_image_callbacks_t, `H5FD_file_image_op_t`,
  H5FIM_UG..

  см.: H5LTopen_file_image(), H5Fget_file_image(), H5Pset_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks(),
   начиная с: 1.8.9

  </details>

  **Реализация C:** [H5Pfapl.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3288)

  Источник: [H5Ppublic.h:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3721) · [Адаптер LMX: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53374) · [H5Ppublic.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3758) · [Адаптер LMX: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_287c58657d9d6b37).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L55145)

  H5Pget_file_locking() извлекает значения свойств блокировки файлов для списка свойств доступа к файлам, указанного `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_locking`](../../docs/core_catalog/bindings/document.lm2#L55145):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.7

  </details>

  **Реализация C:** [H5Pfapl.c:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5047)

  Источник: [H5Ppublic.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3759) · [Адаптер LMX: document.lm2:55134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55134) · [H5Ppublic.h:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3775) · [Адаптер LMX: document.lm2:55134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_21210195f97935ac).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L53640)

  Сопоставляется с function H5Pget_file_space_strategy().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space`](../../docs/core_catalog/bindings/document.lm2#L53640):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space(input_plist_id input_strategy input_threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: Когда эта function устарела?

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdeprec.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-659)

  Источник: [H5Ppublic.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10586) · [Адаптер LMX: document.lm2:53629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53629) · [H5Ppublic.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10605) · [Адаптер LMX: document.lm2:53629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ffe53412dcb6b21).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L53677)

  H5Pget_file_space_strategy() извлекает стратегию управления файловым пространством, состояние постоянного свободного пространства и пороговое значение в parameter `strategy`, `persist`  и порог соответственно.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L53677):**

  ```lm2
  document\hdf5\hdf5\H5Pget_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения библиотеки по умолчанию, возвращаемые, если H5Pset_file_space_strategy() не была вызвана:

  `strategy` - #H5F_FSPACE_STRATEGY_FSM_AGGR
  `persist`   - 0
  `threshold` - 1

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfcpl.c:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1282)

  Источник: [H5Ppublic.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2858) · [Адаптер LMX: document.lm2:53663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53663) · [H5Ppublic.h:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2887) · [Адаптер LMX: document.lm2:53663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f8e1758e068e562).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55720)

  H5Pget_istore_k() запрашивает 1/2 rank индексированного B-дерева storage.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_istore_k`](../../docs/core_catalog/bindings/document.lm2#L55720):**

  ```lm2
  document\hdf5\hdf5\H5Pget_istore_k(input_plist_id input_ik)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument `ik` может быть null pointer (NULL).
  Эта function действительна только для списков свойств создания файлов.

  1.6.4 `ik` type parameter изменен на \em без знака.

  см.: H5Pset_istore_k()

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-621)

  Источник: [H5Ppublic.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2889) · [Адаптер LMX: document.lm2:55710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55710) · [H5Ppublic.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2912) · [Адаптер LMX: document.lm2:55710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4685b696cb648e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L53725)

  H5Pget_libver_bounds() извлекает нижнюю и верхнюю границы версий выпуска библиотеки HDF5, которые косвенно определяют версии format object, используемые при создании object в файле.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L53725):**

  ```lm2
  document\hdf5\hdf5\H5Pget_libver_bounds(input_plist_id input_low input_high)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это свойство извлекается из списка свойств доступа к файлу, указанного parameter `fapl_id.`.

  Значение, возвращаемое в parameter `low` и `high`, является одним из перечисляемых значений в структуре #H5F_libver_t, которая определена в H5Fpublic.h.

  1.10.2 Добавьте #H5F_LIBVER_V18 к перечисленным определениям в
  #H5F_libver_t

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfapl.c:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2887)

  Источник: [H5Ppublic.h:3798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3798) · [Адаптер LMX: document.lm2:53714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53714) · [H5Ppublic.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3828) · [Адаптер LMX: document.lm2:53714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c39c53deb33aea2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55375)

  H5Pget_local_heap_size_hint() запрашивает список свойств создания группы, `plist_id`, на предмет ожидаемого размера локальной heap, \p size_hint, для групп исходного стиля, т. е. для групп стиля, использовавшегося до версии HDF5 1.8.0. . См. H5Pset_local_heap_size_hint() для дальнейшего обсуждения.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L55375):**

  ```lm2
  document\hdf5\hdf5\H5Pget_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-183)

  Источник: [H5Ppublic.h:9018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9018) · [Адаптер LMX: document.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55364) · [H5Ppublic.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9037) · [Адаптер LMX: document.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2af0cfec745332a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L53474)

  H5Pget_multi_type() извлекает type настройки данных из списка свойств доступа к файлу или передачи данных. `fapl_id.` Это позволяет пользовательскому приложению указывать type данных, к которым приложение желает получить доступ, чтобы приложение могло получить file handle для низкоуровневого доступа к конкретному member набора файлов MULTI, в которых хранится этот type данных. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); дополнительную информацию см. в документации по виртуальному файловому уровню.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_multi_type`](../../docs/core_catalog/bindings/document.lm2#L53474):**

  ```lm2
  document\hdf5\hdf5\H5Pget_multi_type(input_fapl_id input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type данных, возвращаемых в `type`, будет одним из тех, которые перечислены при обсуждении parameter `type` в описании function H5Pset_multi_type().

  Использование этой function подходит только для файла HDF5, записанного в виде набора файлов с помощью файлового драйвера MULTI.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2113)

  Источник: [H5Ppublic.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4035) · [Адаптер LMX: document.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53462) · [H5Ppublic.h:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4067) · [Адаптер LMX: document.lm2:53462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f647fa0f13637ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55861)

  H5Pget_relax_file_integrity_checks() извлекает значение ослабленной проверки целостности файла в `flags` для списка свойств доступа к файлу, указанного в `plist_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L55861):**

  ```lm2
  document\hdf5\hdf5\H5Pget_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.4

  </details>

  **Реализация C:** [H5Pfapl.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6481)

  Источник: [H5Ppublic.h:5867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5867) · [Адаптер LMX: document.lm2:55851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55851) · [H5Ppublic.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5884) · [Адаптер LMX: document.lm2:55851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bac587d46e3a6406).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57192)

  H5Pget_shared_mesg_index() извлекает type сообщения и настройки минимального размера сообщения из списка свойств создания файла `plist_id` для index сообщения заголовка общего object, указанного `index_num.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57192):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  index_num указывает index. `index_num` имеет нулевой index, поэтому в файле с тремя index они будут иметь номера 0, 1,
   и 2.

  mesg_type_flags  и `min_mesg_size` будут содержать соответственно type сообщений и минимальный размер в byte сообщений, которые могут храниться в этом index.

  Допустимые type сообщений описаны в H5Pset_shared_mesg_index().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-869)

  Источник: [H5Ppublic.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2913) · [Адаптер LMX: document.lm2:57179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57179) · [H5Ppublic.h:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2944) · [Адаптер LMX: document.lm2:57179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17c49682dc2541da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55735)

  H5Pget_shared_mesg_nindexes() извлекает количество index сообщений заголовка общего object в указанном списке свойств создания файла `plist_id.`

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L55735):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение `nindexes` равно 0 (ноль), сообщения заголовка общего object отключаются в файлах, созданных с помощью этого списка свойств.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-778)

  Источник: [H5Ppublic.h:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2946) · [Адаптер LMX: document.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55724) · [H5Ppublic.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2968) · [Адаптер LMX: document.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55724)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53a49e4d3cebb185).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55959)

  H5Pget_shared_mesg_phase_change() извлекает пороговые значения для хранения index сообщений заголовка общего object в файле. Эти пороговые значения фазового изменения определяют точку, в которой механизм хранения index переходит от более компактного format списка к более ориентированному на производительность format B-дерева и наоборот.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L55959):**

  ```lm2
  document\hdf5\hdf5\H5Pget_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию index сообщения заголовка общего object изначально сохраняется в виде компактного списка. Когда количество сообщений в index превышает указанный порог `max_list`, storage переключается на format B-дерева для повышения производительности. Если количество сообщений впоследствии упадет ниже порога `min_btree`, index вернется к format списка.

  Если для `max_list` установлено значение 0 (ноль), index сообщений заголовка общего object в файле всегда будут храниться как B-деревья.

  plist_id задает список свойств создания файла.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1144)

  Источник: [H5Ppublic.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2969) · [Адаптер LMX: document.lm2:55945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55945) · [H5Ppublic.h:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3003) · [Адаптер LMX: document.lm2:55945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b56f7c4d26632f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L55439)

  H5Pget_sizes() извлекает размер offset и длин, используемых в файле HDF5. Эта function действительна только для списков свойств создания файлов.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sizes`](../../docs/core_catalog/bindings/document.lm2#L55439):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-441)

  Источник: [H5Ppublic.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3004) · [Адаптер LMX: document.lm2:55428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55428) · [H5Ppublic.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3025) · [Адаптер LMX: document.lm2:55428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_438dacedbc17f2b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54681)

  H5Pget_small_data_block_size() извлекает текущие настройки размера небольшого блока данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L54681):**

  ```lm2
  document\hdf5\hdf5\H5Pget_small_data_block_size(input_fapl_id input_size)
  ```

  <a id="worked-capi_7fe56921787dc521"></a>
  **Пример на LMX · `H5Pget_small_data_block_size`**

  Проверим ответ HDF5 после `H5Pget_small_data_block_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_small_data_block_size(fapl_id size)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если возвращаемое значение равно нулю (0), механизм небольших блоков данных для файла отключен.

  с: 1.4.4

  </details>

  **Реализация C:** [H5Pfapl.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2719)

  Источник: [H5Ppublic.h:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4146) · [Адаптер LMX: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54663) · [H5Ppublic.h:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4164) · [Адаптер LMX: document.lm2:54663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7fe56921787dc521).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55915)

  H5Pget_sym_k() извлекает размер B-дерева таблицы символов 1/2 rank и конечного узла таблицы символов 1/2 size.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_sym_k`](../../docs/core_catalog/bindings/document.lm2#L55915):**

  ```lm2
  document\hdf5\hdf5\H5Pget_sym_k(input_plist_id input_ik input_lk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function действительна только для списков свойств создания файлов.

  Если для parameter установлено значение NULL, этот parameter не извлекается.

  1.6.4 `ik` type parameter изменен на \em без знака 1.6.0 type parameter `ik` изменен с int на unsigned

  см.: H5Pset_sym_k()

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-539)

  Источник: [H5Ppublic.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3026) · [Адаптер LMX: document.lm2:55903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55903) · [H5Ppublic.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3058) · [Адаптер LMX: document.lm2:55903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e0ea80df1f444e1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54736)

  H5Pget_userblock() извлекает размер пользовательского блока в списке свойств создания файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_userblock`](../../docs/core_catalog/bindings/document.lm2#L54736):**

  ```lm2
  document\hdf5\hdf5\H5Pget_userblock(input_plist_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-357)

  Источник: [H5Ppublic.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3059) · [Адаптер LMX: document.lm2:54727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54727) · [H5Ppublic.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3075) · [Адаптер LMX: document.lm2:54727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_416ded0b4a87d470).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51653)

  H5Pset_btree_ratios() устанавливает коэффициенты разделения B-дерева для списка свойств передачи dataset. Коэффициенты разделения определяют, какой процент детей попадает в первый узел, когда узел разделяется.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_btree_ratios`](../../docs/core_catalog/bindings/document.lm2#L51653):**

  ```lm2
  document\hdf5\hdf5\H5Pset_btree_ratios(input_plist_id input_left input_middle input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отношение `left` используется, когда узел разделения является самым левым узлом на своем уровне в дереве; соотношение `right` используется, когда узел разделения является самым правым узлом на своем уровне; а во всех остальных случаях используется соотношение `middle`.

  Узел, который является единственным узлом на своем уровне в дереве, при разбиении использует соотношение `right`.

  Все соотношения являются действительными числами от 0 до 1 включительно.

  -------------------------------------------------------------------------
  function: H5Pset_btree_ratios

  Цель: устанавливает коэффициенты разделения B-дерева для списка свойств передачи dataset. Коэффициенты разделения определяют, какой процент детей попадает в первый узел, когда узел разделяется.  Коэффициент LEFT используется, когда узел разделения является самым левым узлом на своем уровне в дереве; соотношение RIGHT — это когда узел разделения является самым правым узлом на своем уровне; и соотношение MIDDLE для всех остальных случаев.  Узел, который является единственным узлом на своем уровне в дереве, при разделении использует соотношение RIGHT.  Все соотношения являются действительными числами от 0 до 1 включительно.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1472)

  Источник: [H5Pdxpl.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1454) · [H5Ppublic.h:8070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8070) · [Адаптер LMX: document.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51640)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bb41d8c968fb3d57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L53078)

  Когда файл создается или открывается для записи с помощью основного драйвера виртуального файла (VFD) с включенной опцией резервного хранилища, основной драйвер можно настроить на отслеживание изменений в файле и запись только измененных byte.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_core_write_tracking`](../../docs/core_catalog/bindings/document.lm2#L53078):**

  ```lm2
  document\hdf5\hdf5\H5Pset_core_write_tracking(input_fapl_id input_is_enabled input_page_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function отслеживания записи включается и отключается с помощью \p is_enabled. По умолчанию отслеживание записи отключено или отключено.

  Чтобы избежать большого количества небольших операций записи, изменения можно объединить в страницы заданного пользователем размера \p page_size.

  Установка `page_size` в 1 позволяет отслеживать без агрегирования страниц.

  Опция резервного хранилища устанавливается с помощью function H5Pset_fapl_core.

  Эта function предназначена только для использования с ядром VFD и должна использоваться после вызова H5Pset_fapl_core(). Использование этой function с любым другим VFD является ошибкой.

  Использование этой function является ошибкой, если flag резервного хранилища не установлен с помощью H5Pset_fapl_core().

  Эта function применяется только к операции записи резервного хранилища, которая обычно происходит при очистке или закрытии файла. Эта function не имеет никакого отношения к parameter приращения, переданному в H5Pset_fapl_core().

  Для оптимальной производительности parameter `page_size` должен быть степенью двойки.

  Установка размера страницы на 0.

  1.8.14 C является ошибкой. function, измененная в этом выпуске, возвращает ошибку, если для `page_size` установлено значение 0 (ноль).

  -------------------------------------------------------------------------
  function: H5Pset_core_write_tracking

  Назначение: включает/отключает отслеживание записи ядра VFD и размер агрегирования страниц.

  внимание:
  с: 1.8.13

  </details>

  **Реализация C:** [H5FDcore.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-498)

  Источник: [H5FDcore.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDcore.c&lang=ru#line-487) · [H5Ppublic.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4331) · [Адаптер LMX: document.lm2:53063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53063)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b9405339125ec92).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L52427)

  H5Pset_family_offset() устанавливает свойство offset в списке свойств доступа к файлу `fapl_id`, чтобы пользовательское приложение могло получить file handle для низкоуровневого доступа к определенному member семейства файлов. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); см. `VFLTN`).

  **Результат:** \herr_t

  Успех: Неотрицательное значение.
  Неудача: отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_family_offset`](../../docs/core_catalog/bindings/document.lm2#L52427):**

  ```lm2
  document\hdf5\hdf5\H5Pset_family_offset(input_fapl_id input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `offset` представляет собой offset в byte от начала файла HDF5, определяющее определенное пользователем местоположение в файле HDF5.
  file handle, который ищет пользовательское приложение, относится к конкретному файлу-member связанного семейства файлов, которому сопоставлено это offset.

  Использование этой function подходит только для файла HDF5, записанного как семейство файлов с помощью файлового драйвера `FAMILY`.

  -------------------------------------------------------------------------
  function: H5Pset_family_offset

  Цель: Установить offset для семейного водителя.  Этот список свойств доступа к файлу будет передан H5Fget_vfd_handle или H5FDget_vfd_handle для получения file handle VFD.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2009)

  Источник: [H5Pfapl.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-1996) · [H5Ppublic.h:4574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4574) · [Адаптер LMX: document.lm2:52415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52415)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ad24e63be792eae9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46973)

  H5Pset_fclose_degree() устанавливает степень свойства степени закрытия файла в списке свойств доступа к файлу `fapl_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_fclose_degree`](../../docs/core_catalog/bindings/document.lm2#L46973):**

  ```lm2
  document\hdf5\hdf5\H5Pset_fclose_degree(input_fapl_id input_degree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение `degree` определяет, насколько агрессивно H5Fclose() обращается с object внутри файла, которые остаются открытыми, когда H5Fclose() вызывается для закрытия этого файла. `degree` может иметь любое из четырех допустимых значений:

  <table>
  <tr>
  <th>Имя степени</th>
  <th>Поведение H5Fclose при отсутствии открытого object в файле</th>
  <th>Поведение H5Fclose при открытом object(ах) в файле</th>
  </tr>
  <tr>
  <td>#H5F_CLOSE_WEAK</td>
  <td>Фактический файл закрыт.</td>
  <td>Доступ к идентификатору файла прекращен; фактическое закрытие файла откладывается до тех пор, пока не будут закрыты все object в файле. </td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_SEMI</td>
  <td>Фактический файл закрыт. </td>
  <td>function возвращает FAILURE</td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_STRONG</td>
  <td>Фактический файл закрыт. </td>
  <td>Все открытые object, оставшиеся в файле, закрываются, затем файл закрывается. закрыто</td>
  </tr>
  <tr>
  <td>#H5F_CLOSE_DEFAULT</td>
  <td>Драйвер VFL выбирает поведение. В настоящее время все драйверы VFL устанавливают для этого значения значение #H5F_CLOSE_WEAK, за исключением драйвера MPI-I/O, который устанавливает для него значение #H5F_CLOSE_SEMI.</td>
  <td></td>
  </tr>

  </table>

  -------------------------------------------------------------------------
  function: H5Pset_fclose_degree.

  Назначение: Устанавливает степень поведения закрытия файла.

  предупреждение: если файл открывается несколько раз и не закрывается, для каждой операции открытия должна использоваться одна и та же настройка степени закрытия файла.
  Например, если файл уже открыт с #H5F_CLOSE_WEAK, вызов H5Fopen() с #H5F_CLOSE_STRONG завершится неудачно.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2481)

  Источник: [H5Pfapl.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2471) · [H5Ppublic.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4606) · [Адаптер LMX: document.lm2:46962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46962)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_59fc5087e6e0437a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L54078)

  H5Pset_file_image() позволяет приложению предоставить образ файла, который будет использоваться в качестве исходного содержимого файла. Вызов H5Pset_file_image() создает копию buffer, указанного в buf_ptr, размером `buf_len.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_image`](../../docs/core_catalog/bindings/document.lm2#L54078):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image(input_fapl_id input_buf_ptr input_buf_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мотивация:
  H5Pset_file_image() и другие элементы HDF5 используются для загрузки образа файла HDF5 в системную memory и открытия этого изображения как обычного файла HDF5. Затем приложение может использовать файл без дополнительных затрат на дисковый ввод-вывод.

  Рекомендуемое чтение:
  Эта function является частью набора function операций с файлами и изображениями. Перед использованием этого набора function настоятельно рекомендуется изучить руководство H5FIM_UG. См. раздел «См. также» ниже, где приведены ссылки на другие элементы операций с изображением файла HDF5.

  H5LTopen_file_image()
  H5Fget_file_image()
  H5Pget_file_image()
  H5Pset_file_image_callbacks()
  H5Pget_file_image_callbacks()

  `H5FIM_UG`

  Внутри H5Pset_file_image_callbacks():
  callback #H5FD_file_image_callbacks_t callback #H5FD_file_image_op_t

  1.8.13 Подпрограмма Fortran добавлена в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Pset_file_image

  Назначение: Устанавливает исходный образ файла. Некоторые файловые драйверы могут инициализировать начальные данные в файле из buffer.

  см.:
  с: 1.8.9

  </details>

  **Реализация C:** [H5Pfapl.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2989)

  Источник: [H5Pfapl.c:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2978) · [H5Ppublic.h:4667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4667) · [Адаптер LMX: document.lm2:54065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f70b8dabc76cf890).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53399)

  H5Pset_file_image_callbacks() устанавливает callback для работы с изображениями файлов в memory.

  **Результат:** \herr_t \n
  **Режимы сбоя**: из-за взаимодействия между этой function и H5Pset_file_image() и H5Pget_file_image(),
  H5Pset_file_image_callbacks()  произойдет сбой, если изображение файла уже установлено в списке свойств доступа к целевому файлу, `fapl_id.`.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_image_callbacks`](../../docs/core_catalog/bindings/document.lm2#L53399):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_image_callbacks(input_fapl_id input_callbacks_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_file_image_callbacks() позволяет приложению контролировать управление buffer изображений файлов посредством определяемых пользователем callback.
  Эти callback можно использовать для управления buffer изображений файлов в списках свойств и с некоторыми драйверами файлов.

  H5Pset_file_image_callbacks() необходимо использовать до того, как какое-либо изображение файла будет установлено в списке свойств доступа к файлу. Как только изображение файла будет установлено, function завершится сбоем.

  Подпрограммы callback, установленные с помощью H5Pset_file_image_callbacks(), вызываются, когда выделяется новый buffer изображения файла, когда существующий buffer изображения файла копируется или изменяется размер, или когда buffer изображения файла выводится из использования.

  Некоторые файловые драйверы позволяют использовать определяемые пользователем callback для выделения, освобождения и копирования внутреннего buffer драйвера, что потенциально позволяет осуществлять оптимизацию, например, избегать больших операций `malloc` и `memcpy` или выполнять подробное журналирование.

  С точки зрения библиотеки HDF5 операции callback H5FD_file_image_callbacks_t.image_malloc "image_malloc",
  H5FD_file_image_callbacks_t.image_memcpy "image_memcpy",
  H5FD_file_image_callbacks_t.image_realloc "image_realloc",  и H5FD_file_image_callbacks_t.image_free "image_free"  должны быть идентичны операциям соответствующих вызовов стандартной библиотеки C (`malloc`, `memcpy`,
  realloc и `free`).

  Хотя операции должны быть идентичными, callback образа файла имеют больше parameter. return value `H5FD_file_image_callbacks_t`.image_malloc "image_malloc"  и H5FD_file_image_callbacks_t.image_realloc "image_realloc"  идентичны return value `malloc` и `realloc.`. return value H5FD_file_image_callbacks_t.image_malloc "image_malloc"  и H5FD_file_image_callbacks_t.image_free "image_free"  отличаются от return value `memcpy` и `free` тем, что return value H5FD_file_image_callbacks_t.image_memcpy "image_memcpy"  и H5FD_file_image_callbacks_t.image_free "image_free"  также могут указывать на сбой.

  callback и их parameter, а также структура и `ENUM`, необходимые для их использования, описаны ниже.

  Структура callback и \TText{ENUM:}

  callback, установленные H5Pset_file_image_callbacks(), используют структуру и `ENUM`, которые определены следующим образом:

  Структура #H5FD_file_image_callbacks_t служит контейнером для callback и pointer на данные, предоставленные пользователем.
  Структура определяется следующим образом:
  H5FDpublic.h H5FD_file_image_callbacks_t_snip

  Элементы #H5FD_file_image_op_t используются callback для вызова определенных операций с изображениями файлов. ENUM определяется следующим образом:
  H5FDpublic.h H5FD_file_image_op_t_snip

  Элементы #H5FD_file_image_op_t используются в следующих
  callback:

  - callback `H5FD_file_image_callbacks_t`.image_malloc "image_malloc"  содержит pointer на function, которая должна появиться в HDF5, чтобы иметь функциональность, идентичную function стандартного вызова библиотеки C `malloc`().

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_malloc_snip

  - callback `H5FD_file_image_callbacks_t`.image_memcpy "image_memcpy"
   содержит pointer на function, которая должна появиться в HDF5, чтобы иметь функциональные возможности, идентичные function стандартного вызова `memcopy`() библиотеки C, за исключением того, что в случае сбоя она возвращает `NULL`. (Подпрограмма библиотеки C `memcpy` определена так, чтобы во всех случаях возвращать parameter `dest`.)

  - Установка `H5FD_file_image_callbacks_t`.image_memcpy "image_memcpy"
   в `NULL` указывает, что HDF5 должен вызывать процедуру стандартной библиотеки C `memcpy`() при копировании buffer.

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_memcpy_snip

  - callback `H5FD_file_image_callbacks_t`.image_realloc "image_realloc"  содержит pointer на function, которая должна появиться в HDF5, чтобы иметь функциональные возможности, идентичные function стандартного вызова библиотеки C `realloc`().

  - Установка `H5FD_file_image_callbacks_t`.image_realloc "image_realloc"
   в `NULL` указывает, что HDF5 должен вызывать стандартную процедуру библиотеки C `realloc`() при изменении размера buffer изображений файлов.

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_realloc_snip

  - callback `H5FD_file_image_callbacks_t`.image_free "image_free"  содержит pointer на function, которая должна выглядеть как HDF5, чтобы иметь функциональность, идентичную стандартной function вызова `free`() библиотеки C, за исключением того, что она вернет успех `0` (`SUCCEED`) on и ошибку \c -1 (`FAIL`) on.

  - Установка `H5FD_file_image_callbacks_t`.image_free "image_free"
   в `NULL` указывает, что HDF5 должен вызывать стандартную процедуру библиотеки C `free`() при освобождении buffer изображений файлов.

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h image_free_snip

  - callback `H5FD_file_image_callbacks_t`.udata_copy "udata_copy"
   содержит pointer на function, которая с точки зрения HDF5 выделяет buffer подходящего размера, копирует содержимое предоставленного `udata` в новый buffer и возвращает адрес нового buffer. В случае сбоя function возвращает NULL. Эта function необходима, если указан parameter udata, отличный от NULL, чтобы можно было скопировать списки свойств, содержащие callback изображений. Если parameter `udata` ниже — `NULL`, то этот parameter также должен быть `NULL`.

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h udata_copy_snip

  — callback `H5FD_file_image_callbacks_t`.udata_free "udata_free"
   содержит pointer на function, которая, с точки зрения HDF5, освобождает блок пользовательских данных. Эта function необходима, если указан parameter udata, отличный от NULL, чтобы списки свойств, содержащие callback изображений, можно было отбросить без утечки memory. Если parameter udata ниже — `NULL`, этот parameter также должен быть `NULL`.

  - Подпись #H5FD_file_image_callbacks_t:
  H5FDpublic.h udata_free_snip

  - `**udata**`,  — последнее field в структуре #H5FD_file_image_callbacks_t, предоставляет pointer на определяемые пользователем данные. Этот pointer будет передан в callback H5FD_file_image_callbacks_t.image_malloc "image_malloc",
  H5FD_file_image_callbacks_t.image_memcpy "image_memcpy",
  H5FD_file_image_callbacks_t.image_realloc "image_realloc",  и H5FD_file_image_callbacks_t.image_free "image_free" .
  Определите udata как `NULL`, если пользовательские данные не предоставлены.

  -------------------------------------------------------------------------
  function: H5Pset_file_image_callbacks

  Назначение: устанавливает callback для изображений файлов. Некоторые файловые драйверы позволяют использовать определяемые пользователем callback для выделения, освобождения и копирования внутреннего buffer драйверов, что потенциально позволяет умному пользователю выполнять оптимизацию, например избегать больших вызовов malloc и memcpys, или выполнять подробное журналирование.

  с: 1.8.9

  </details>

  **Реализация C:** [H5Pfapl.c:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3186)

  Источник: [H5Pfapl.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-3172) · [H5Ppublic.h:4715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4715) · [Адаптер LMX: document.lm2:53374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53374)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_863d23647d694f79).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L53058)

  H5Pset_file_locking() переопределяет настройку flag блокировки файла по умолчанию, которая была установлена при настройке библиотеки.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_locking`](../../docs/core_catalog/bindings/document.lm2#L53058):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_locking(input_fapl_id input_use_file_locking input_ignore_when_disabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот параметр можно переопределить с помощью переменной среды `HDF5_USE_FILE_LOCKING`.

  Блокировка файлов используется при создании/открытии файла для предотвращения проблемного доступа к файлу.

  -------------------------------------------------------------------------
  function: H5Pset_file_locking

  Назначение: устанавливает значения свойств блокировки файлов.

  Переопределяет настройку flag блокировки файлов по умолчанию, которая была установлена ​​при настройке библиотеки.

  Может быть переопределено переменной среды HDF5_USE_FILE_LOCKING.

  Блокировка файлов используется при создании/открытии файла для предотвращения проблемного доступа к файлу.

  с: 1.10.7

  </details>

  **Реализация C:** [H5Pfapl.c:5009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5009)

  Источник: [H5Pfapl.c:4990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4990) · [H5Ppublic.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4883) · [Адаптер LMX: document.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53047)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3f26c1f44d2726f5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46991)

  Сопоставляется с function H5Pset_file_space_strategy().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space`](../../docs/core_catalog/bindings/document.lm2#L46991):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space(input_plist_id input_strategy input_threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_file_space

  Назначение: сопоставлено с H5Pset_file_space_strategy().

  устарела: Когда эта function устарела?

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdeprec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-525)

  Источник: [H5Pdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-515) · [H5Ppublic.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10564) · [Адаптер LMX: document.lm2:46978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90c4169272d8a2f4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L47029)

  H5Pset_file_space_strategy() устанавливает стратегию обработки файлового пространства, определяет наличие или отсутствие свободного пространства (`persist`) и устанавливает размер раздела свободного пространства `threshold` в списке свойств создания файла `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_file_space_strategy`](../../docs/core_catalog/bindings/document.lm2#L47029):**

  ```lm2
  document\hdf5\hdf5\H5Pset_file_space_strategy(input_plist_id input_strategy input_persist input_threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #H5F_fspace_strategy_t — это структура, определенная в H5Fpublic.h как
  следует:

  H5Fpublic.h H5F_fspace_strategy_t_snip

  Этот параметр нельзя изменить в течение всего срока существования файла.

  Поскольку стратегии #H5F_FSPACE_STRATEGY_AGGR и #H5F_FSPACE_STRATEGY_NONE не используют менеджеры свободного пространства, настройки `persist` и `threshold` для этих стратегий будут игнорироваться.

  -------------------------------------------------------------------------
  function: H5Pset_file_space_strategy

  Назначение: Устанавливает "strategy", который библиотека использует для управления файловым пространством. Устанавливает значение "persist" для сохранения или отсутствия свободного пространства. Устанавливает значение "threshold", которое менеджер(ы) свободного пространства будут использовать для отслеживания разделов свободного пространства. Игнорируйте "persist" и "threshold" для стратегий, которые не используют менеджеры свободного пространства.

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfcpl.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1215)

  Источник: [H5Pfcpl.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1201) · [H5Ppublic.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3100) · [Адаптер LMX: document.lm2:47013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47013)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_353a0bfb61fec799).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56782)

  H5Pset_istore_k() устанавливает размер parameter, используемого для управления B-деревьями для индексации фрагментированных dataset. Эта function действительна только для списков свойств создания файлов.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_istore_k`](../../docs/core_catalog/bindings/document.lm2#L56782):**

  ```lm2
  document\hdf5\hdf5\H5Pset_istore_k(input_plist_id input_ik)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ik — это половина ранга дерева, в котором хранятся фрагментированные необработанные данные. В среднем такое дерево будет заполнено на 75% или будет иметь средний ранг 1.5, умноженный на значение `ik.`.

  Библиотека HDF5 использует (`ik*2`) как максимальное количество записей перед разделением узла B-дерева. Поскольку для хранения количества записей узла B-дерева в файле HDF5 используются только byte 2, (`ik*2`) не может превышать 65536. Значением по умолчанию для ik является 32.

  1.6.4 `ik` . type parameter изменен на `unsigned.`.

  -------------------------------------------------------------------------
  function: H5Pset_istore_k

  Назначение: IK — это половина ранга дерева, в котором хранятся фрагментированные необработанные данные.  В среднем такое дерево будет заполнено на 75% или будет иметь средний ранг 1.5, умноженный на значение IK.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-577)

  Источник: [H5Pfcpl.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-565) · [H5Ppublic.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3137) · [Адаптер LMX: document.lm2:56771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e2d04ba52557a77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L47062)

  H5Pset_libver_bounds() управляет диапазоном версий библиотеки, которые будут использоваться при создании object в файле. Версии format object определяются косвенно из версий выпуска библиотеки, указанных в вызове.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L47062):**

  ```lm2
  document\hdf5\hdf5\H5Pset_libver_bounds(input_plist_id input_low input_high)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это свойство задается в списке свойств доступа к файлу, указанном parameter `fapl_id.`.

  parameter `low` задает самые ранние возможные версии format, которые библиотека будет использовать при создании object в файле.  Обратите внимание, что самое раннее возможное отличается от самого раннего, поскольку некоторые function, представленные в версиях библиотеки позже 1.0.0 , привели к обновлениям format object.
  parameter `high` устанавливает последние версии format, которые
  библиотеке будет разрешено использовать при создании object в файле.

  parameter `low` и `high` должны быть одним из перечисляемых значений в структуре #H5F_libver_t, которая определена в H5Fpublic.h.

  #H5F_LIBVER_LATEST эквивалентен наибольшему явно пронумерованному значению API в #H5F_libver_t, что указывает на то, что на данный момент это последний доступный format.

  Библиотека поддерживает следующие пары (`low`, `high`)
  комбинаций, полученных из значений #H5F_libver_t:

  <table>
  <tr>
  <th>Value `low` и `high`</th>
  <th>Result</th>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_EARLIEST high=<any other version but not #H5F_LIBVER_LATEST></td>
  <td>
  . Библиотека создаст object с самыми ранними возможными версиями format.
  Библиотека позволит создавать object с использованием последних версий format, доступных для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, которые создают object или function,
  доступный для версий библиотеки выше указанной в `high`, произойдет сбой. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V18 high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для версии библиотеки 1.8.x.
  Библиотека позволит создавать object в последних версиях format, доступных для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, создающие object или function, доступные для версий библиотеки выше
  указанная версия в `high` завершится ошибкой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с этим parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V110 high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для выпуска библиотеки 1.10.x.
  Библиотека позволит создавать object в последних версиях format, доступных для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, создающие доступные object или function.
  к версиям библиотеки, превышающим версию, указанную в high, произойдет сбой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с этим parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V112 high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для версии библиотеки 1.12.x.
  Библиотека позволит создавать object в последних версиях format, доступных для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, создающие object или function, доступные для версий библиотеки, превышающих версию, указанную в высоком значении, завершатся ошибкой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с этим parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V114 high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для выпуска библиотеки 1.14.x.
  Библиотека позволит создавать object с использованием новейших
  версии format, доступные для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, создающие object или function, доступные для версий библиотеки, превышающих версию, указанную в высоком значении, завершатся ошибкой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с этим parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_V200 high=<any version higher than `low` but not #H5F_LIBVER_LATEST></td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для выпуска библиотеки 2.0.x.
  Библиотека позволит создавать object в последних версиях format, доступных для выпуска библиотеки, указанного в значении `high`.
  Вызовы API, создающие object или function, доступные для версий библиотеки, превышающих версию, указанную в high, завершатся ошибкой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с помощью этого parameter. </td>
  </tr>
  <tr>
  <td>`low`=high </td>
  <td>
  Библиотека создаст object в последнем format.
  версии, доступные для указанного выпуска библиотеки.
  object, написанные с этим parameter, могут быть доступны для меньшего диапазона версий библиотеки, чем в случае, если для parameter low установлено значение #H5F_LIBVER_EARLIEST.
  API . Вызовы, создающие object или function, доступные для версий библиотеки старше указанного выпуска, завершатся ошибкой.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с этим parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_EARLIEST
  high=#H5F_LIBVER_LATEST</td>
  <td>
  Библиотека создаст object с самыми ранними возможными версиями format.
  Библиотека позволит создавать object с использованием последних версий format, доступных для последней версии.  См. примечание № H5F_LIBVER_LATEST под таблицей.
  Это настройка библиотеки по умолчанию, обеспечивающая максимальную совместимость format. </td>
  </tr>
  <tr>
  <td>`low`=<any version lower than `high`>
  high=#H5F_LIBVER_LATEST</td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для версии библиотеки `low.`.
  Библиотека позволит создавать object с использованием последних версий format, доступных для последней версии.  См. примечание *H5F_LIBVER_LATEST* под таблицей.
  Этот parameter позволяет пользователям воспользоваться новейшими function и улучшениями производительности библиотеки.
  Более ранние версии библиотеки могут не иметь доступа к object, созданным с помощью этого parameter. </td>
  </tr>
  <tr>
  <td>`low`=#H5F_LIBVER_LATEST high=#H5F_LIBVER_LATEST</td>
  <td>
  Библиотека создаст object с последними версиями format, доступными для последнего выпуска.
  Библиотека позволит создавать object с использованием последних версий format, доступных для последней версии.  См. примечание *H5F_LIBVER_LATEST* под таблицей.
  Этот parameter позволяет пользователям воспользоваться новейшими function и улучшениями производительности библиотеки.
  Однако object, написанные с этим parameter, могут быть доступны для меньшего диапазона версий библиотеки, чем в случае, если для parameter low установлено значение #H5F_LIBVER_EARLIEST.
  Более ранние версии библиотеки могут не иметь доступа
  object, созданные с помощью этого parameter. </td>
  </tr>
  </table>

  Настройки по умолчанию: `low`=#H5F_LIBVER_V18, `high`=#H5F_LIBVER_LATEST.

  2.0.0  Настройка по умолчанию для `low` изменена на #H5F_LIBVER_V18

  1.10.2 #H5F_LIBVER_V18 добавлена к перечисленным определениям в
  #H5F_libver_t.

  -------------------------------------------------------------------------
  function: H5Pset_libver_bounds

  Назначение: указывает, какие версии format файла библиотека должна использовать при создании object.  LOW — самая ранняя версия HDF5.
  библиотека, которая гарантированно сможет получить доступ к созданным object (format некоторых object в файле HDF5 может не меняться между версиями библиотеки HDF5, что, возможно, позволяет более ранним версиям библиотеки HDF5 получать доступ к этим object), а HIGH — это последняя версия библиотеки, необходимая для доступа к созданным object (более поздние версии Библиотека HDF5 также сможет получить доступ к этим object).

  LOW используется, чтобы потребовать, чтобы object использовали более современный format, а HIGH используется, чтобы запретить object использовать более современный format.

  Специальные значения H5F_FORMAT_EARLIEST и H5F_FORMAT_LATEST можно использовать следующим образом: Установка для LOW и HIGH значения H5F_FORMAT_LATEST приведет к созданию файлов, object которых используют последнюю версию format файла, доступную в текущей библиотеке HDF5 для каждого созданного object.
  Установка для LOW и HIGH значения H5F_FORMAT_EARLIEST приведет к созданию файлов, которые всегда требуют использования самой ранней версии format файла для каждого созданного object. [примечание!  LOW=HIGH=H5F_FORMAT_EARLIEST  не реализован в версии 1.8.0 , и установка LOW и HIGH на H5F_FORMAT_EARLIEST в настоящее время приведет к ошибке].

  В настоящее время единственными двумя допустимыми комбинациями для этой процедуры являются:
  LOW = H5F_FORMAT_EARLIEST  и HIGH = H5F_FORMAT_LATEST ( — настройка по умолчанию, при которой создаются object самой ранней версии, возможной для
  для каждого object, но без верхнего предела версии, которую можно создать, если для поддержки function, запрошенной с помощью процедуры HDF5 библиотеки API, требуется более новая версия format object), а также LOW = H5F_FORMAT_LATEST
   и HIGH = H5F_FORMAT_LATEST (, описанные выше).

  Значения LOW и HIGH, установленные с помощью этой процедуры, накладываются на каждый вызов API библиотеки HDF5, который создает object в файле.  API называет это
  нарушает format LOW или HIGH. Привязка завершится ошибкой.

  Установка значений LOW и HIGH не повлияет на чтение/запись существующих object, а только на создание новых object.

  Примечание. Со временем мы хотим добавить к перечисляемому type H5F_libver_t дополнительные значения, указывающие значения выпуска библиотеки, в котором format файла был изменен (например, "H5F_FORMAT_1_2_0" для изменений format файла в ветке выпуска 1.2.x и, возможно, даже "H5F_FORMAT_1_4_2" для
  изменение в середине ветки выпуска 1.4.x и т. д.).

  Добавление дополнительных значений позволит приложениям выполнять такие настройки, как
  следующее:
  LOW = H5F_FORMAT_EARLIEST, HIGH = H5F_FORMAT_1_2_0 => Создавайте object в самом раннем возможном format и не допускайте создания object, для которых требуется версия библиотеки выше 1.2.x (это вариант использования «убедиться, что <application>, связанный с v1.2.x библиотеки, может прочитать созданный файл»)

  LOW = H5F_FORMAT_1_4_2, HIGH = H5F_FORMAT_LATEST => создание object
  по крайней мере, с той версией своего format, которую использует библиотека 1.4.2 , и разрешать любую более позднюю версию format object, необходимую для представления используемых function.
  (Это вариант использования «обязательно используйте <new feature> в format файла» (возможно, <new feature> меньше или масштабируется лучше, чем более ранняя версия, которая в противном случае использовалась бы))

  LOW = H5F_FORMAT_1_2_0, HIGH = H5F_FORMAT_1_6_0 =>  создает object, по крайней мере, с той версией format, которая соответствует библиотеке 1.2.x.
  использует и не разрешает создавать object, для которых требуется версия библиотеки выше 1.6.x.
  (Не уверен в конкретном варианте использования этих настроек, хотя, вероятно, это просто логическая комбинация двух предыдущих; он просто выпадает как возможный/логичный (если окажется, что его каким-то образом сложно реализовать, мы всегда можем запретить его))

  Примечание #2: мы говорили о том, следует ли включать значения перечисления только для библиотеки.
  версии, в которых format изменился, и решили, что разработчикам приложений будет меньше путаницы, если мы включим значения перечисления для выпусков библиотеки _all_, а затем сопоставим их с предыдущим фактическим выпуском библиотеки, format которого был изменен.

  Примечание #3: перечисленное определение для H5F_libver_t в 1.10:
  typedef enum H5F_libver_t { H5F_LIBVER_ERROR = -1,
  H5F_LIBVER_EARLIEST = 0,
  H5F_LIBVER_V18 = 1,
  H5F_LIBVER_V110 = 2,
  H5F_LIBVER_NBOUNDS
  } H5F_libver_t;
  #define H5F_LIBVER_LATEST       H5F_LIBVER_V110

  Библиотека поддерживает пять пар комбинаций (низкая, высокая) через H5Pset_libver_bounds():
  1) H5F_LIBVER_EARLIEST, H5F_LIBVER_V18
  2) H5F_LIBVER_EARLIEST, H5F_LIBVER_LATEST
  4) H5F_LIBVER_V18, H5F_LIBVER_V18
  4) H5F_LIBVER_V18, H5F_LIBVER_LATEST
  5) H5F_LIBVER_LATEST, H5F_LIBVER_LATEST
  . Подробное описание см. в RFC: Установка границ для создания object в HDF5 1.10.0..

  примечание: *H5F_LIBVER_LATEST*:
  Поскольку 2.0.x также имеет #H5F_LIBVER_LATEST, верхний предел используемых версий format отсутствует.  То есть, если для поддержки функции серии 2.0.x требуется более новая версия format, этот параметр позволит создать object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfapl.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2842)

  Источник: [H5Pfapl.c:2740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2740) · [H5Ppublic.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4936) · [Адаптер LMX: document.lm2:47049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffc647897216f222).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L56100)

  H5Pset_local_heap_size_hint() используется с группами HDF5 оригинального стиля (см. «Мотивация» ниже) для указания ожидаемого максимального размера локальной heap size_hint для групп, созданных с помощью списка свойств создания группы `plist_id.`. Библиотека HDF5 затем использует \p size_hint для выделения непрерывное локальное пространство heap в файле для каждой группы, созданной с помощью `plist_id.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           size_hint = max_number_of_group_members  *
                       (average_length_of_group_member_link_names + 2)
  ```

  **Форма вызова [`H5Pset_local_heap_size_hint`](../../docs/core_catalog/bindings/document.lm2#L56100):**

  ```lm2
  document\hdf5\hdf5\H5Pset_local_heap_size_hint(input_plist_id input_size_hint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для групп с большим количеством участников или с очень небольшим количеством участников подходящее начальное значение `size_hint` будет равно ожидаемому количеству member группы, умноженному на среднюю длину имен member группы, плюс небольшой запас:
  Если известно, что будут группы с нулевым количеством участников, использование списка свойств создания группы с `size_hint`, установленным на 1 (один), будет гарантировать наименьшую возможную локальную heap для каждой из этих групп.

  Установка `size_hint` в ноль (0) заставляет библиотеку сделать разумную оценку размера локальной heap по умолчанию.

  Мотивация:
  В ситуациях, когда требуется обратная совместимость, в частности, когда для чтения файла могут использоваться библиотеки до версии HDF5 1.8.0 , группы необходимо создавать и поддерживать в исходном стиле. Это поведение HDF5 по умолчанию. Если обратная совместимость с библиотеками версий до 1.8.0  не вызывает беспокойства, большую эффективность можно получить с помощью компактных и индексированных групп нового format.

  См. \Bold{Реализации групп в HDF5:} во введении H5G API  (внизу).\n H5Pset_local_heap_size_hint() полезен для настройки размера файла, когда файлы содержат группы исходного стиля либо с нулевым количеством member, либо с очень большим количеством member.\n Исходный стиль групп HDF5, единственный стиль, доступный до Версия HDF5 1.8.0,  хорошо подходила для групп среднего размера, но не была оптимизирована ни для очень маленьких, ни для очень больших групп.

  Этот исходный стиль остается стилем по умолчанию, но в HDF5 версии 1.8.0:
   были представлены две новые реализации групп — компактные группы для размещения от нуля до небольшого числа member и индексированные группы для тысяч или десятков тысяч member... или миллионов, если этого требует ваше приложение.\n Подсказка о размере локальной heap, `size_hint`, является parameter настройки производительности для групп исходного стиля. Как указано выше, группа HDF5 может состоять из нуля, нескольких или десятков тысяч участников.

  Поскольку исходный стиль групп HDF5 хранит метаданные для всех этих member группы в едином format в локальной heap, размер этих метаданных (и, следовательно, размер локальной heap) может сильно различаться от группы к группе. Чтобы разумно распределить пространство и избежать ненужной фрагментации локальной heap, может оказаться полезным предоставить библиотеке подсказку относительно вероятного конечного размера локальной heap. Это может быть особенно ценно, когда известно, что в конечном итоге в группе будет очень много участников.

  Это также может быть полезно для экономии места в файле, если известно, что в определенных группах никогда не будет участников.

  -------------------------------------------------------------------------
  function: H5Pset_local_heap_size_hint

  Цель: Установить "size hint" для создания локальных heap для группы.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pgcpl.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-145)

  Источник: [H5Pgcpl.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pgcpl.c&lang=ru#line-135) · [H5Ppublic.h:9169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9169) · [Адаптер LMX: document.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c32dd2eb6d02c2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46907)

  H5Pset_multi_type() устанавливает свойство \Emph{type данных} в списке свойств доступа к файлам. `fapl_id.` Этот параметр позволяет пользовательскому приложению указать type данных, к которым приложение желает получить доступ, чтобы приложение могло получить file handle для низкоуровневого доступа к конкретному member набора файлов \TText{MULTI}, в которых хранится этот type данных. file handle извлекается отдельным вызовом H5Fget_vfd_handle() (или, в особых случаях, H5FDget_vfd_handle(); см. `VFLTN`.

  **Результат:** \herr_t

  Успех: Неотрицательное значение.
  Неудача: отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_multi_type`](../../docs/core_catalog/bindings/document.lm2#L46907):**

  ```lm2
  document\hdf5\hdf5\H5Pset_multi_type(input_fapl_id input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype, указанный в `type`, может быть одним из следующих:

  <table>
  <tr>
  <td>#H5FD_MEM_SUPER</td>    <td>Данные суперблока </td>
  </tr>
  <tr>
  <td>#H5FD_MEM_BTREE</td>    <td>B-дерево данных </td>
  </tr>
  <tr>
  <td>#H5FD_MEM_DRAW</td>    <td>Необработанные данные dataset </td>
  </tr>
  <tr>
  <td>#H5FD_MEM_GHEAP</td>    <td>Глобальная heap data</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_LHEAP</td>    <td>Локальная heap данных</td>
  </tr>
  <tr>
  <td>#H5FD_MEM_OHDR</td>    <td>Данные заголовка object</td>
  </tr>
  </table>

  Эта function используется только при доступе к файлу HDF5, записанному как набор файлов с файловым драйвером \TText{MULTI}.

  -------------------------------------------------------------------------
  function: H5Pset_multi_type

  Цель: Установить datatype для нескольких драйверов.  Этот список свойств доступа к файлу будет передан H5Fget_vfd_handle или H5FDget_vfd_handle для получения file handle VFD.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pfapl.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2079)

  Источник: [H5Pfapl.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2066) · [H5Ppublic.h:5316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5316) · [Адаптер LMX: document.lm2:46894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46894)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d41e8fc8a8f3cbf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56913)

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS подавляет проверки целостности для обнаружения необычно высоких значений количества неиспользуемых bit в class числовых datatype (H5T_INTEGER, H5T_FLOAT,  и H5T_BITFIELD).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_relax_file_integrity_checks`](../../docs/core_catalog/bindings/document.lm2#L56913):**

  ```lm2
  document\hdf5\hdf5\H5Pset_relax_file_integrity_checks(input_plist_id input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #H5F_RFIC_UNUSUAL_NUM_UNUSED_NUMERIC_BITS подавляет проверки целостности для обнаружения необычно высоких значений количества неиспользуемых bit в class числовых datatype (H5T_INTEGER, H5T_FLOAT,  и H5T_BITFIELD). Проверки целостности запускаются, когда точность datatype (т. е. количество bit, содержащих фактические данные) меньше половины размера datatype, а размер datatype превышает 1 byte. Например, datatype с точностью до bit 15 и размером в byte 4 (т. е. bit 32) выдаст ошибку, но datatype с bit точности 17 и размером в byte 4 не выдаст ошибку, а datatype с точностью до bit 1, 2,  или 3 и размер byte 1 выдают ошибку. #H5F_RFIC_ALL ослабляет все вышеописанные проверки целостности.

  Неправильно закодированные или поврежденные метаданные в файле собственного format HDF5 могут привести к некорректному поведению библиотеки, если метаданные не имеют контрольной суммы.  Проверки целостности в библиотеке выявляют эти обстоятельства и выдают ошибки при обнаружении неверных метаданных.
  К сожалению, некоторые проверки целостности для обнаружения этих обстоятельств могут ошибочно выдать ошибку для действительного файла HDF5, который был намеренно создан с этими конфигурациями.
  Установка соответствующих flag с помощью этой процедуры ослабит проверку целостности файлов для этих допустимых файлов и подавит ошибки при доступе к object с этими конфигурациями.

  Библиотека также выдает ошибки, когда эти конфигурации используются для создания object, предотвращая их непреднамеренное создание приложениями.  Установка соответствующего flag с помощью этой процедуры также подавляет эти ошибки при создании, хотя использование этой процедуры и соответствующих flag все равно будет необходимо при доступе к файлам, созданным с помощью этих конфигураций.

  Более полное решение, позволяющее избежать ошибок как при создании object, так и при доступе к нему, — использовать подпрограмму H5Pset_libver_bounds с нижней границей не ниже #H5F_LIBVER_V18 при создании object с этими конфигурациями.  Это заставит библиотеку подсчитывать контрольную сумму метаданных файла, что позволит правильно обнаружить случайное повреждение данных и правильно выдать ошибки без двусмысленности.

  -------------------------------------------------------------------------
  function: H5Pset_relax_file_integrity_checks

  Цель: ослабить некоторые проверки целостности файлов, которые могут выдавать ошибки для допустимых файлов, которые потенциально могут привести к некорректному поведению библиотеки в случае неверных или поврежденных данных.

  с: 1.14.4

  </details>

  **Реализация C:** [H5Pfapl.c:6446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6446)

  Источник: [H5Pfapl.c:6434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6434) · [H5Ppublic.h:5813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5813) · [Адаптер LMX: document.lm2:56900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c3960ce5564e2300).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57353)

  H5Pset_shared_mesg_index() используется для настройки указанного index сообщения заголовка общего object, установки type сообщений, которые могут храниться в index, и минимального размера каждого сообщения.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_index`](../../docs/core_catalog/bindings/document.lm2#L57353):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_index(input_plist_id input_index_num input_mesg_type_flags input_min_mesg_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  plist_id определяет список свойств создания файла.

  index_num указывает index, который необходимо настроить.
  index_num имеет нулевой index, поэтому в файле с тремя index они будут иметь номера 0, 1,  и 2.

  mesg_type_flags  и `min_mesg_size`, обозначающие соответственно type и минимальный размер сообщений, которые могут храниться в этом index.

  Допустимые type сообщений:

  <table>
  <tr>
  <td>#H5O_SHMESG_NONE_FLAG</td>
  <td>Нет общих сообщений</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_SDSPACE_FLAG</td>
  <td>Простое сообщение dataspace</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_DTYPE_FLAG</td>
  <td>Сообщение datatype</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_FILL_FLAG</td>
  <td>Заполните значение message</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_PLINE_FLAG</td>
  <td>Фильтр сообщения конвейера</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_ATTR_FLAG</td>
  <td>Атрибут сообщения</td>
  </tr>
  <tr>
  <td>#H5O_SHMESG_ALL_FLAG</td>
  <td>Все type сообщений; то есть эквивалентно следующему:
  (#H5O_SHMESG_SDSPACE_FLAG | #H5O_SHMESG_DTYPE_FLAG |
  #H5O_SHMESG_FILL_FLAG | #H5O_SHMESG_PLINE_FLAG |
  #H5O_SHMESG_ATTR_FLAG)</td>
  </tr>
  </table>

  -------------------------------------------------------------------------
  function: H5Pset_shared_mesg_index

  Цель: настроить заданный index общих сообщений.  Устанавливает type сообщений, которые должны храниться в этом index, и минимальный размер сообщения в index.

  INDEX_NUM имеет нулевой index (в файле с тремя index они имеют номера 0, 1,  и 2).

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-811)

  Источник: [H5Pfcpl.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-796) · [H5Ppublic.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3167) · [Адаптер LMX: document.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57340)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c03c7cf64b7224cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56813)

  H5Pset_shared_mesg_nindexes() устанавливает количество index сообщений заголовка общего object в указанном списке свойств создания файла.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_nindexes`](../../docs/core_catalog/bindings/document.lm2#L56813):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_nindexes(input_plist_id input_nindexes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот параметр определяет количество index сообщений заголовков общих object, `nindexes`, которые будут доступны в файлах, созданных с помощью этого списка свойств. Эти index затем можно настроить с помощью H5Pset_shared_mesg_index().

  Если для `nindexes` установлено значение 0 (ноль), сообщения заголовка общего object отключаются в файлах, созданных с помощью этого списка свойств.

  Существует ограничение #H5O_SHMESG_MAX_NINDEXES (8) , которое можно установить с помощью H5Pset_shared_mesg_nindexes(). Если указать значение `nindexes`, превышающее это значение, произойдет ошибка.

  -------------------------------------------------------------------------
  function: H5Pset_shared_mesg_nindexes

  Цель: установить количество index сообщения заголовка общего object (SOHM), указанных в этом списке свойств.  Если это значение равно нулю, то сообщения заголовка общего object для этого файла отключены.

  Эти index затем можно настроить с помощью H5Pset_shared_mesg_index.  H5Pset_shared_mesg_phase_chage
  , который также управляет настройками всех index.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-744)

  Источник: [H5Pfcpl.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-727) · [H5Ppublic.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3236) · [Адаптер LMX: document.lm2:56801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56801)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3d33fad551214512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57318)

  H5Pset_shared_mesg_phase_change() устанавливает пороговые значения для хранения index сообщений заголовка общего object в файле. Эти пороговые значения фазового изменения определяют точку, в которой механизм хранения index переходит от более компактного format списка к более ориентированному на производительность format B-дерева и наоборот.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_shared_mesg_phase_change`](../../docs/core_catalog/bindings/document.lm2#L57318):**

  ```lm2
  document\hdf5\hdf5\H5Pset_shared_mesg_phase_change(input_plist_id input_max_list input_min_btree)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию index сообщения заголовка общего object изначально сохраняется в виде компактного списка. Когда количество сообщений в index превышает пороговое значение `max_list`, storage переключается на B-дерево для повышения производительности. Если количество сообщений впоследствии упадет ниже порога `min_btree`, index вернется к format списка.

  Если для `max_list` установлено значение 0 (ноль), index сообщений заголовка общего object в файле будут созданы как B-деревья и никогда не вернутся к спискам.

  plist_id задает список свойств создания файла.

  -------------------------------------------------------------------------
  function: H5Pset_shared_mesg_phase_change

  Цель: устанавливает значения отсечения для index, хранящих сообщения заголовка общего object в этом файле.  Если в index содержится более max_list сообщений, этот index станет B-деревом.
  Аналогично, index B-дерева, содержащий менее сообщений min_btree, будет преобразован в список.

  Если max_list равен нулю, то index SOHM в этом файле никогда не будут списками, а будут созданы как B-деревья.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfcpl.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1095)

  Источник: [H5Pfcpl.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-1078) · [H5Ppublic.h:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3268) · [Адаптер LMX: document.lm2:57303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57303)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_66dad18b22368059).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L56409)

  H5Pset_sizes() устанавливает размер offset и длины в byte, используемых для адресации object в файле HDF5. Эта function действительна только для списков свойств создания файлов. При передаче значения 0 для одного из parameter сохраняется текущее значение. Значение по умолчанию для обоих значений такое же, как sizeof(hsize_t) в библиотеке (обычно 8 byte). В настоящее время допустимыми значениями являются 2, 4, 8  и 16.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sizes`](../../docs/core_catalog/bindings/document.lm2#L56409):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sizes(input_plist_id input_sizeof_addr input_sizeof_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_sizes

  Назначение: Устанавливает размер файлов, address и размеры.	PLIST_ID должен быть списком свойств создания файла.  Значение 0 приводит к тому, что свойство не изменяется.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-389)

  Источник: [H5Pfcpl.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-377) · [H5Ppublic.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3304) · [Адаптер LMX: document.lm2:56395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef022c151ac168c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L52453)

  H5Pset_small_data_block_size() резервирует блоки по byte `size` для непрерывного хранения части необработанных данных dataset \Emph{small}. Затем библиотека HDF5 записывает необработанные данные из небольших dataset в это зарезервированное пространство, тем самым уменьшая ненужные разрывы внутри блоков метаданных и улучшая производительность ввода-вывода.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_small_data_block_size`](../../docs/core_catalog/bindings/document.lm2#L52453):**

  ```lm2
  document\hdf5\hdf5\H5Pset_small_data_block_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Небольшой блок данных фактически выделяется при первой записи в файл соответствующего небольшого dataset. Пространство для части необработанных данных этого небольшого dataset выделяется внутри небольшого блока данных.
  Необработанные данные из каждого последующего небольшого dataset также записываются в небольшой блок данных до тех пор, пока он не будет заполнен; дополнительные небольшие блоки данных выделяются по мере необходимости.

  Библиотека HDF5 использует алгоритм, который определяет, выиграет ли производительность ввода-вывода от использования этого механизма с каждым dataset, поскольку в файле выделяется место для хранения. Больший размер приведет к тому, что этот механизм будет использоваться с большими dataset.

  Небольшой размер блока данных задается как свойство выделения в списке свойств доступа к файлу, указанном `fapl_id.`.

  Установка `size` в ноль (\TText{0}) отключает механизм небольших блоков данных.

  -------------------------------------------------------------------------
  function: H5Pset_small_data_block_size

  Цель: устанавливает минимальный размер выделения блоков необработанных данных "small", когда H5FD_FEAT_AGGREGATE_SMALLDATA устанавливается драйвером VFL.
  Каждому блоку необработанных данных "small" выделяется этот размер, а затем из этого блока выделяются фрагменты необработанных данных, которые достаточно малы для размещения.

  Значение по умолчанию установлено на 2048 (byte), что указывает на то, что необработанные данные, меньшие этого значения, будут предприняты для объединения в (как минимум) блоки по 2 КБ в файле.  Установка значения 0 с помощью этой function API отключит агрегацию необработанных данных "small", даже если драйвер VFL попытается использовать эту стратегию.

  с: 1.4.4

  </details>

  **Реализация C:** [H5Pfapl.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2689)

  Источник: [H5Pfapl.c:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2669) · [H5Ppublic.h:5433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5433) · [Адаптер LMX: document.lm2:52431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f650708bdb647574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L57270)

  H5Pset_sym_k() устанавливает размер parameter, используемых для управления узлами таблицы символов.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_sym_k`](../../docs/core_catalog/bindings/document.lm2#L57270):**

  ```lm2
  document\hdf5\hdf5\H5Pset_sym_k(input_plist_id input_ik input_lk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function действительна только для списков свойств создания файлов.
  Передача нулевого значения (0) для одного из parameter сохраняет текущее значение.

  ik — это половина ранга B-дерева, хранящего таблицу символов для группы. Внутренние узлы таблицы символов заполнены в среднем на 75%. То есть средний ранг дерева в 1.5 умножен на значение `ik.`. Библиотека HDF5 использует (`ik*2`) в качестве максимального количества записей перед разделением узла B-дерева. Поскольку для хранения количества записей узла B-дерева в файле HDF5 используются только byte 2, (`ik*2`) не может превышать 65536. Значение по умолчанию для `ik` — 16.

  lk — половина количества символов, которые могут храниться в узле таблицы символов. Узел таблицы символов — это лист дерева таблицы символов, который используется для хранения группы. Когда символы вставляются в группу случайным образом, узлы таблицы символов группы в среднем заполнены на 75%. То есть они содержат 1.5, умноженное на количество символов, указанное в `lk.`. Значением по умолчанию для `lk` является 4.

  1.6.4 `ik` . type parameter изменен на \em без знака.
  1.6.0 type parameter `ik` изменен с int на unsigned.

  -------------------------------------------------------------------------
  function: H5Pset_sym_k

  Назначение: IK — это половина ранга дерева, в котором хранится таблица символов для группы.  Внутренние узлы таблицы символов заполнены в среднем на 75%.  То есть средний ранг дерева равен 1.5, умноженному на значение IK.

  LK , и составляет половину количества символов, которые могут храниться в узле таблицы символов.  Узел таблицы символов — это лист дерева таблицы символов, который используется для хранения группы.  Когда символы вставляются в группу случайным образом, узлы таблицы символов группы в среднем заполнены на 75%.  То есть они
  содержат 1.5, умноженное на количество символов, указанное в LK.

  Любой из IK и LK (или даже оба) могут быть равны нулю, и в этом случае это значение остается неизменным.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-495)

  Источник: [H5Pfcpl.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-472) · [H5Ppublic.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3328) · [Адаптер LMX: document.lm2:57259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aecf46cf342dba29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L52514)

  H5Pset_userblock() устанавливает размер пользовательского блока списка свойств создания файла. Размер пользовательского блока по умолчанию — 0; ему может быть присвоена любая степень 2, равная 512 или выше (512, 1024, 2048, etc.).

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_userblock`](../../docs/core_catalog/bindings/document.lm2#L52514):**

  ```lm2
  document\hdf5\hdf5\H5Pset_userblock(input_plist_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_userblock

  Назначение: устанавливает field размера пользовательского блока в списке свойств создания файла.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pfcpl.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-314)

  Источник: [H5Pfcpl.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfcpl.c&lang=ru#line-303) · [H5Ppublic.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3370) · [Адаптер LMX: document.lm2:52503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e207fb04d5a4fd1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Преобразование и передача данных

| Аргументы | Назначение и использование |
| --- | --- |
| `dims` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `dxpl_id`, `dapl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `expression`, `boundary`, `alloc_func`, `alloc_info`, `free_func`, `free_info`, `selection_io_mode`, `dims` | Выражение преобразования данных, граница вызова append-callback и аллокаторы variable-length данных с их состоянием; selection_io_mode выбирает способ I/O выборки. |

- [`document\hdf5\H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55769)

  Мотивация: Пользователь может запросить выполнение выбора ввода-вывода через список свойств передачи данных (DXPL). Это можно использовать для включения коллективного ввода-вывода с преобразованием type или для пользовательских VFD, которые поддерживают векторный или выборочный ввод-вывод. Однако существуют условия, при которых HDF5 может отказаться от выбора или векторного ввода-вывода и вместо этого выполнить устаревший (скалярный) ввод-вывод. Эта function позволяет пользователю определить, какой type или type ввода-вывода были фактически выполнены.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_actual_selection_io_mode`](../../docs/core_catalog/bindings/document.lm2#L55769):**

  ```lm2
  document\hdf5\hdf5\H5Pget_actual_selection_io_mode(input_plist_id input_actual_selection_io_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_actual_selection_io_mode() позволяет пользователю определить, какие type ввода-вывода были фактически выполнены с необработанными данными во время последней операции ввода-вывода, которая использовала `plist_id.`. Это свойство устанавливается после завершения всех операций ввода-вывода; в случае сбоя ввода-вывода он не будет установлен.

  H5Pget_no_selection_io_cause() можно использовать для определения причины, по которой не был выполнен выбор или векторный ввод-вывод.

  Допустимые битовые флаги, возвращаемые в `actual_selection_io_mode`, перечислены ниже.

  - #H5D_SCALAR_IO Скалярный (или устаревший MPIO) ввод-вывод был выполнен.
  - #H5D_VECTOR_IO Выполнен векторный ввод-вывод.
  - #H5D_SELECTION_IO Выполнен выбор ввода-вывода

  0 или несколько из них могут присутствовать в `actual_selection_io_mode` в поразрядном виде, поскольку одна операция может запускать несколько instance ввода-вывода, возможно, разных type.  Значение `0` указывает на то, что во время операции ввод-вывод необработанных данных не выполнялся.

  Имейте в виду, что эта function будет включать только ввод-вывод необработанных данных, выполняемый на диск или с диска как часть последней операции ввода-вывода.  Любой ввод-вывод метаданных, включая ввод-вывод атрибутов и компактных dataset, игнорируется.
  Также возможно, что данные были кэшированы в cache фрагментов dataset или в сеточном buffer, что может предотвратить попадание ввода-вывода на диск и, таким образом, предотвратить его подсчет этой function.

  с: 1.14.3

  </details>

  **Реализация C:** [H5Pdxpl.c:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2474)

  Источник: [H5Ppublic.h:8706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8706) · [Адаптер LMX: document.lm2:55757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55757) · [H5Ppublic.h:8759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8759) · [Адаптер LMX: document.lm2:55757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55757)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30d87e7967f1f1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57055)

  H5Pget_append_flush() получает следующую информацию из списка свойств доступа к dataset, `dapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57055):**

  ```lm2
  document\hdf5\hdf5\H5Pget_append_flush(input_dapl_id input_dims input_boundary input_func input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Граница состоит из размеров, установленных в списке свойств доступа, которые используются для определения того, когда размер измерения dataset достигает границы. Извлекаются только размеры границ не более `dims`, а `dims` не будет превышать соответствующее значение, установленное в списке свойств.

  func — это определяемая пользователем callback, которая вызывается, когда размер добавленного измерения dataset достигает границы, а udata — это определяемые пользователем входные данные для callback.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1352)

  Источник: [H5Ppublic.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7310) · [Адаптер LMX: document.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57040) · [H5Ppublic.h:7341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7341) · [Адаптер LMX: document.lm2:57040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57040)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78bc168b870d169e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L54282)

  H5Pget_data_transform() извлекает выражение преобразования данных, ранее установленное в списке свойств передачи dataset `plist_id` с помощью H5Pset_data_transform().

  **Результат:** Успех: размер выражения преобразования. Неудача: отрицательное значение.

  **Форма вызова [`H5Pget_data_transform`](../../docs/core_catalog/bindings/document.lm2#L54282):**

  ```lm2
  document\hdf5\hdf5\H5Pget_data_transform(input_plist_id input_expression input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_data_transform() можно использовать как для получения выражения преобразования, так и для запроса его размера.

  Если `expression` не NULL, в buffer записывается до `size` byte выражения преобразования данных. Если `expression` равен NULL, `size` , то он игнорируется и function ничего не записывает в buffer. function всегда возвращает размер выражения преобразования данных.

  Если для размера выражения возвращается 0, для списка свойств не существует выражения преобразования данных.

  В случае возникновения ошибки buffer, на который указывает `expression`, не изменяется, и function возвращает отрицательное значение.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1042)

  Источник: [H5Ppublic.h:7911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7911) · [Адаптер LMX: document.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54270) · [H5Ppublic.h:7948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7948) · [Адаптер LMX: document.lm2:54270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_208e6134bdfdc7bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L43600)

  H5Pget_edc_check() запрашивает список свойств передачи dataset `plist`, чтобы определить, включено ли обнаружение ошибок для операций чтения данных.

  **Результат:** Возвращает `H5Z_ENABLE_EDC` или `H5Z_DISABLE_EDC` в случае успеха; в противном случае возвращает отрицательное значение.

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_edc_check`](../../docs/core_catalog/bindings/document.lm2#L43600):**

  ```lm2
  document\hdf5\hdf5\H5Pget_edc_check(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pget_edc_check

  Цель: включить или отключить обнаружение ошибок в процессе чтения dataset.  Этот алгоритм обнаружения ошибок зависит от того, какой пользователь выберет ранее.  Эта function не может контролировать процесс записи.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1288)

  Источник: [H5Pdxpl.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1275) · [H5Ppublic.h:7949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7949) · [Адаптер LMX: document.lm2:43590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56adafcf48f1dc97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55324)

  H5Pget_hyper_vector_size() извлекает количество векторов ввода-вывода, которые необходимо накопить в memory перед их передачей на нижние уровни библиотеки HDF5 для чтения или записи фактических данных.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L55324):**

  ```lm2
  document\hdf5\hdf5\H5Pget_hyper_vector_size(input_fapl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Число векторов ввода-вывода, заданное в списке свойств передачи dataset `fapl_id`, возвращается в `size.`. Если не используется значение по умолчанию, `size` был ранее установлен с помощью вызова H5Pset_hyper_vector_size().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1669)

  Источник: [H5Ppublic.h:7968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7968) · [Адаптер LMX: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55314) · [H5Ppublic.h:7990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7990) · [Адаптер LMX: document.lm2:55314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_da7a3a271905f1d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L55035)

  H5Pget_io_threads() получает свойство "I/O threads enabled" из списка свойств передачи dataset. `plist_id.` Это свойство определяет, разрешено ли библиотеке использовать внутреннюю многопоточность для ускорения ввода-вывода. Значение по умолчанию для io_threads_enabled — true. Однако внутренняя многопоточность должна быть включена с помощью H5TSset_internal_threads(), прежде чем библиотека сможет использовать thread для ускорения ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_io_threads`](../../docs/core_catalog/bindings/document.lm2#L55035):**

  ```lm2
  document\hdf5\hdf5\H5Pget_io_threads(input_plist_id input_io_threads_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function присутствует только в том случае, если библиотека построена с поддержкой thread, т. е. когда определен `H5_HAVE_THREADS`.  Это обычный случай; исключениями являются сборки без пакета потоковой обработки и статических библиотек в Windows.

  с: 2.3.0

  </details>

  **Реализация C:** [H5Pdxpl.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2672)

  Источник: [H5Ppublic.h:8840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8840) · [Адаптер LMX: document.lm2:55024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55024) · [H5Ppublic.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8865) · [Адаптер LMX: document.lm2:55024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c0b4370b58ca3421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L55075)

  H5Pget_modify_write_buf() получает свойство "modify write buffer" из списка свойств передачи dataset `plist_id.`. Это свойство определяет, разрешено ли библиотеке изменять содержимое buffer записи, передаваемых в программы HDF5 API , которым передается plist_id. Значение по умолчанию для modify_write_buf — false.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L55075):**

  ```lm2
  document\hdf5\hdf5\H5Pget_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.1

  </details>

  **Реализация C:** [H5Pdxpl.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2604)

  Источник: [H5Ppublic.h:8790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8790) · [Адаптер LMX: document.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55064) · [H5Ppublic.h:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8810) · [Адаптер LMX: document.lm2:55064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55064)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d6fb1133debf9b2a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55786)

  Мотивация: пользователь может запросить выполнение выбора ввода-вывода через список свойств передачи данных (DXPL). Это можно использовать для включения коллективного ввода-вывода с преобразованием type или для пользовательских VFD, которые поддерживают векторный или выборочный ввод-вывод. Однако существуют условия, при которых HDF5 может отказаться от выбора или векторного ввода-вывода и вместо этого выполнить устаревший (скалярный) ввод-вывод.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_no_selection_io_cause`](../../docs/core_catalog/bindings/document.lm2#L55786):**

  ```lm2
  document\hdf5\hdf5\H5Pget_no_selection_io_cause(input_plist_id input_no_selection_io_cause)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_no_selection_io_cause() можно использовать для определения того, был ли применен выборочный или векторный ввод-вывод для последнего предыдущего вызова ввода-вывода.
  Если выбор или векторный ввод-вывод не использовался, эта function извлекает причину(ы), которые препятствуют выполнению выбора или векторного ввода-вывода для этого вызова ввода-вывода.  Свойства, полученные этой function, устанавливаются до выполнения ввода-вывода и сохраняются даже в случае сбоя ввода-вывода.

  Если запрос ввода-вывода выбора возвращается к векторному вводу-выводу, это не считается вводом-выводом выбора "breaking" этой function, поскольку векторный ввод-вывод по-прежнему передает всю информацию файловому драйверу в одном callback.

  Допустимые значения, возвращаемые в `no_selection_io_cause`, перечислены ниже. Если существует несколько причин, это побитовое OR соответствующих причин.

  - #H5D_SEL_IO_DISABLE_BY_API Выбор ввода-вывода не был выполнен, поскольку эта function была отключена API.
  - #H5D_SEL_IO_NOT_CONTIGUOUS_OR_CHUNKED_DATASET Выбор ввода-вывода не был выполнен, поскольку dataset не был ни непрерывным, ни фрагментированным.
  - #H5D_SEL_IO_CONTIGUOUS_SIEVE_BUFFER Выбор ввода-вывода не был выполнен из-за сеточного buffer для непрерывного dataset.
  - #H5D_SEL_IO_NO_VECTOR_OR_SELECTION_IO_CB Выбор ввода-вывода не был выполнен, поскольку VFD не имеет векторного или выборочного callback ввода-вывода.
  - #H5D_SEL_IO_PAGE_BUFFER Выбор ввода-вывода не был выполнен из-за страничного buffer.
  - #H5D_SEL_IO_DATASET_FILTER Выбор ввода-вывода не был выполнен из-за фильтров dataset.
  - #H5D_SEL_IO_CHUNK_CACHE Выбор ввода-вывода не был выполнен из-за cache фрагментов.
  - #H5D_SEL_IO_TCONV_BUF_TOO_SMALL Выбор ввода-вывода не был выполнен, поскольку buffer преобразования type слишком мал.
  - #H5D_SEL_IO_BKG_BUF_TOO_SMALL Выбор ввода-вывода не был выполнен, поскольку фоновый buffer преобразования type слишком мал.
  - #H5D_SEL_IO_DEFAULT_OFF Выбор ввода-вывода не был выполнен, поскольку режим выбора ввода-вывода — DEFAULT, и библиотека решила, что он отключен для этого случая.

  с: 1.14.1

  </details>

  **Реализация C:** [H5Pdxpl.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2442)

  Источник: [H5Ppublic.h:8644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8644) · [Адаптер LMX: document.lm2:55773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55773) · [H5Ppublic.h:8704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8704) · [Адаптер LMX: document.lm2:55773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d6b151632f7ce192).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L43710)

  H5Pget_preserve() проверяет состояние списка свойств передачи dataset.

  **Результат:** Возвращает 1 или 0 в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: правда или ложь

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_preserve`](../../docs/core_catalog/bindings/document.lm2#L43710):**

  ```lm2
  document\hdf5\hdf5\H5Pget_preserve(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.6.0 parameter flag был изменен с INTEGER на LOGICAL, чтобы лучше соответствовать C API. (Фортран 90)
  1.8.2  устарел.

  -------------------------------------------------------------------------
  function: H5Pget_preserve

  Цель: обратная function H5Pset_preserve().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1216)

  Источник: [H5Pdxpl.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1204) · [H5Ppublic.h:7991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7991) · [Адаптер LMX: document.lm2:43686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43686)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aef44ab37d6c0e60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L53301)

  H5Pget_selection_io() запрашивает выбранный режим ввода-вывода, установленный в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_selection_io`](../../docs/core_catalog/bindings/document.lm2#L53301):**

  ```lm2
  document\hdf5\hdf5\H5Pget_selection_io(input_plist_id input_selection_io_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения, возвращаемые в `selection_io_mode`:
  это H5D_selection_io_mode_t_snip \click4more

  Примечание. Библиотека может не выполнять ввод-вывод выбора, поскольку она запрашивает, если callback макета определяет, что это невозможно.  Подробности см. в H5Pget_no_selection_io_cause().

  с: 1.14.1

  </details>

  **Реализация C:** [H5Pdxpl.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2412)

  Источник: [H5Ppublic.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8617) · [Адаптер LMX: document.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53292) · [H5Ppublic.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8642) · [Адаптер LMX: document.lm2:53292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9562cfdc570161f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53902)

  H5Pget_type_conv_cb() получает пользовательскую callback преобразования datatype `op` в списке свойств передачи dataset dxpl_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L53902):**

  ```lm2
  document\hdf5\hdf5\H5Pget_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `operate_data` является pointer на определяемые пользователем входные данные для callback.

  callback `op` определяет действия, которые приложение должно предпринять в случае возникновения исключения во время преобразования datatype.

  Пожалуйста, обратитесь к function H5Pset_type_conv_cb() для более подробной информации.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1389)

  Источник: [H5Ppublic.h:8016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8016) · [Адаптер LMX: document.lm2:53890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53890) · [H5Ppublic.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8043) · [Адаптер LMX: document.lm2:53890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5bc4c8f1acfa77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53797)

  H5Pget_vlen_mem_manager() — это function-компаньон H5Pset_vlen_mem_manager(), возвращающая parameter, установленные этой function.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L53797):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1588)

  Источник: [H5Ppublic.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8044) · [Адаптер LMX: document.lm2:53779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53779) · [H5Ppublic.h:8068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8068) · [Адаптер LMX: document.lm2:53779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4dd76efb5a2cfdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57035)

  H5Pset_append_flush() устанавливает следующие два действия для dataset, связанного со списком свойств доступа к dataset `dapl_id`:

  **Результат:** \herr_t

  **Форма вызова [`H5Pset_append_flush`](../../docs/core_catalog/bindings/document.lm2#L57035):**

  ```lm2
  document\hdf5\hdf5\H5Pset_append_flush(input_dapl_id input_ndims input_boundary input_func input_udata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов callback `func`, установленной в списке свойств. Очистка dataset, связанного со списком свойств доступа к dataset.

  Когда пользователь добавляет данные в dataset с помощью H5DOappend() и размер нового расширенного измерения dataset достигает указанной границы, библиотека выполнит первое действие, указанное выше. По возвращении из callback библиотека выполнит второе действие, указанное выше, и вернется к пользователю. Если граница не затронута и не установлена, два вышеописанных действия не выполняются.

  Указанная граница обозначается границей parameter. Это размерный array 1 с элементами `ndims`, который должен совпадать с рангом dataspace dataset. При добавлении к dataset по определенному index измерения с помощью H5Dappend() библиотека определяет, что граница достигнута, когда результирующий размер измерения делится на `boundary`[index]. Нулевое значение для border[index] указывает на то, что для этого index измерения граница не установлена.

  Настройка этого свойства будет применяться только к фрагментированному dataset с расширяемым dataspace. dataspace является расширяемым, если оно определено одним из следующих способов:

  dataspace с фиксированным текущим и максимальным размером измерения. dataspace с хотя бы одним неограниченным измерением для максимального размера измерения.

  При создании или открытии фрагментированного dataset библиотека проверит, правильно ли настроена граница, указанная в списке свойств доступа. Библиотека не сможет создать или открыть dataset, если выполняются следующие условия:

  `ndims`, количество элементов границы, не совпадает с рангом dataspace dataset.
  Ненулевое граничное значение указано для нерасширяемого измерения.

  callback `func` должна соответствовать следующему
  прототип:
  H5Dpublic.h H5D_append_cb_t_snip

  parameter callback, как указано выше
  прототип, определяются следующим образом:

  `dataset_id` — идентификатор dataset.
  `cur_dims` — это текущие размеры dataset при достижении границы.
  `user_data` — это определяемые пользователем входные данные.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdapl.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdapl.c&lang=ru#line-1291)

  Источник: [H5Ppublic.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7496) · [Адаптер LMX: document.lm2:57019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57019) · [H5Ppublic.h:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-7570) · [Адаптер LMX: document.lm2:57019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec50b40c654f475b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L48331)

  H5Pset_data_transform() устанавливает преобразование данных, которое будет использоваться для чтения и записи данных. Эта function работает со списком свойств передачи dataset `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_data_transform`](../../docs/core_catalog/bindings/document.lm2#L48331):**

  ```lm2
  document\hdf5\hdf5\H5Pset_data_transform(input_plist_id input_expression)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `expression` представляет собой string, содержащую алгебраическое выражение, например \TText{(5/9.0)*(x-32)} или \TText{x*(x-5)}. Когда dataset считывается или записывается с помощью этого списка свойств, применяется выражение преобразования, при этом `x` заменяется значениями в dataset. При чтении данных значения в файле не изменяются и преобразованные данные возвращаются пользователю.

  Преобразования данных можно применять только к integer dataset или dataset с плавающей запятой. Порядок операций соблюдается, поддерживаются только операции +, -, * и /. Круглые скобки могут быть вложены произвольно и могут использоваться для изменения приоритета.
  При обратной записи данных в dataset преобразованные данные записываются в файл, и невозможно восстановить исходные значения, к которым было применено преобразование.

  -------------------------------------------------------------------------
  function: H5Pset_data_transform

  Цель: Устанавливает выражение преобразования данных.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdxpl.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-982)

  Источник: [H5Pdxpl.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-972) · [H5Ppublic.h:8147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8147) · [Адаптер LMX: document.lm2:48320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b03adc77640e8b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L47645)

  H5Pset_edc_check() устанавливает список свойств передачи dataset `plist`, чтобы включить или отключить обнаружение ошибок при чтении данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_edc_check`](../../docs/core_catalog/bindings/document.lm2#L47645):**

  ```lm2
  document\hdf5\hdf5\H5Pset_edc_check(input_plist_id input_check)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включено или отключено обнаружение ошибок, указывается в parameter проверки. Допустимые значения: #H5Z_ENABLE_EDC (по умолчанию) и
  #H5Z_DISABLE_EDC.

  {Обходной путь:} Библиотека HDF5 выпуска 1.6.2  или более ранней версии сможет читать dataset, созданный или записанный с помощью фильтра контрольной суммы библиотекой HDF5 выпуска 1.6.3  или более поздней версии, если фильтр контрольной суммы отключен для операции чтения. Это можно сделать с помощью вызова H5Pset_edc_check() со значением
  #H5Z_DISABLE_EDC во втором parameter. Это имеет очевидный недостаток: приложение не сможет проверить контрольную сумму, но данные останутся доступными.

  1.6.3 Ошибка в вычислении контрольной суммы в системах с прямым порядком байтов исправлена ​​в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Pset_edc_check

  Цель: включить или отключить обнаружение ошибок в процессе чтения dataset.  Этот алгоритм обнаружения ошибок зависит от того, какой пользователь выберет ранее.  Эта function не может контролировать процесс записи.

  Примечание. Первоначальная реализация обнаружения ошибок, контрольная сумма Fletcher32, поддерживает обнаружение ошибок только для фрагментированных dataset.

  Внимание: фильтр контрольной суммы Fletcher32 EDC, установленный с помощью H5Pset_fletcher32(), был добавлен в HDF5 Release 1.6.0. . Однако в исходной реализации значение контрольной суммы вычислялось неправильно в системах с прямым порядком байтов. Ошибка была исправлена в выпуске HDF5 1.6.3.\n. В результате этого исправления библиотека HDF5 от выпуска 1.6.0  до выпуска 1.6.2  не может прочитать dataset, созданный или записанный в выпуске 1.6.3  или позже, если dataset был создан с фильтром контрольной суммы и фильтр включен. в читальной библиотеке. (Библиотеки выпуска 1.6.3  и более поздних версий понимают более раннюю ошибку и корректируют ее соответствующим образом.)\n
  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1252)

  Источник: [H5Pdxpl.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1239) · [H5Ppublic.h:8181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8181) · [Адаптер LMX: document.lm2:47634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47634)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b00e2c73e3459964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L56116)

  H5Pset_hyper_vector_size() устанавливает количество векторов ввода-вывода, которые должны накапливаться в memory перед их передачей на нижние уровни библиотеки HDF5 для чтения или записи фактических данных.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_hyper_vector_size`](../../docs/core_catalog/bindings/document.lm2#L56116):**

  ```lm2
  document\hdf5\hdf5\H5Pset_hyper_vector_size(input_plist_id input_size)
  ```

  <a id="worked-capi_cef8a020540d0c95"></a>
  **Пример на LMX · `H5Pset_hyper_vector_size`**

  Проверим ответ HDF5 после `H5Pset_hyper_vector_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pset_hyper_vector_size(plist_id size)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Векторы ввода-вывода представляют собой пары offset и длины гиперслоя и генерируются во время ввода-вывода гиперслоя.

  Число векторов ввода-вывода передается в `size` и должно быть установлено в списке свойств передачи dataset. `plist_id.` `size`  должно быть больше, чем 1 (один).

  H5Pset_hyper_vector_size() — function оптимизации ввода-вывода; увеличение vector_size должно обеспечить лучшую производительность, но библиотека будет использовать больше memory во время ввода-вывода Hyperslab. Значение по умолчанию `size` — 1024.

  -------------------------------------------------------------------------
  function: H5Pset_hyper_vector_size

  Цель: Учитывая список свойств передачи dataset, установите количество "I/O vectors" (пар offset и длины), которые должны быть накоплены в memory перед передачей на нижние уровни библиотеки для чтения или записи фактических данных.
  Увеличение числа должно повысить производительность, но использовать больше memory во время ввода-вывода Hyperslab.  Размер вектора должен быть больше 1.

  По умолчанию для ввода-вывода во время чтения/записи гиперслоя используются векторы 1024.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1636)

  Источник: [H5Pdxpl.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1617) · [H5Ppublic.h:8259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8259) · [Адаптер LMX: document.lm2:56104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cef8a020540d0c95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52948)

  H5Pset_io_threads() устанавливает, разрешено ли библиотеке использовать внутреннюю многопоточность для ускорения ввода-вывода. По умолчанию для этого параметра установлено значение true. Однако внутренняя многопоточность должна быть включена с помощью H5TSset_internal_threads(), прежде чем библиотека сможет использовать thread для ускорения ввода-вывода. H5Pset_io_threads() можно использовать для отключения этого ускорения для конкретной операции, даже если внутренняя обработка thread включена глобально.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_io_threads`](../../docs/core_catalog/bindings/document.lm2#L52948):**

  ```lm2
  document\hdf5\hdf5\H5Pset_io_threads(input_plist_id input_io_threads_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_io_threads

  Цель: устанавливает, может ли библиотека использовать глобальный thread pool для ускорения ввода-вывода с помощью одновременного выполнения.

  Примечание. Эта function присутствует только в том случае, если библиотека построена с поддержкой thread, т. е. когда определен `H5_HAVE_THREADS`.  Это обычный случай; исключениями являются сборки без пакета потоковой обработки и статических библиотек в Windows.

  с: 2.3.0

  </details>

  **Реализация C:** [H5Pdxpl.c:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2637)

  Источник: [H5Pdxpl.c:2625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2625) · [H5Ppublic.h:8813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8813) · [Адаптер LMX: document.lm2:52935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52935)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64e71f9f59f500e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52991)

  H5Pset_modify_write_buf() устанавливает, разрешено ли библиотеке изменять содержимое buffer записи, передаваемых в HDF5 API , которым передается список свойств передачи dataset `plist_id.`. Значение по умолчанию для modify_write_buf — false.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_modify_write_buf`](../../docs/core_catalog/bindings/document.lm2#L52991):**

  ```lm2
  document\hdf5\hdf5\H5Pset_modify_write_buf(input_plist_id input_modify_write_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно использовать, чтобы позволить библиотеке выполнять преобразование type на месте при операциях записи для экономии места в memory.  После выполнения вызова API, когда для этого parameter установлено значение true, содержимое buffer записи не определено.

  -------------------------------------------------------------------------
  function: H5Pset_modify_write_buf

  Назначение: позволяет библиотеке изменять содержимое buffer записи.

  Примечание. Если для modify_write_buf установлено значение true, библиотека может нарушить квалификатор const в parameter API для buffer записи.

  с: 1.14.1

  </details>

  **Реализация C:** [H5Pdxpl.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2571)

  Источник: [H5Pdxpl.c:2559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2559) · [H5Ppublic.h:8761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8761) · [Адаптер LMX: document.lm2:52979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64a0928f498b7909).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L53005)

  H5Pset_preserve() устанавливает статус списка свойств передачи dataset на 1 или `0.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_preserve`](../../docs/core_catalog/bindings/document.lm2#L53005):**

  ```lm2
  document\hdf5\hdf5\H5Pset_preserve(input_plist_id input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При чтении или записи составных datatype, когда место назначения частично инициализировано, а чтение/запись предназначено для инициализации других member, необходимо установить для этого свойства значение `1.`. В противном случае конвейер ввода-вывода обрабатывает точки данных назначения как полностью неинициализированные.

  1.8.2 Устарело.

  -------------------------------------------------------------------------
  function: H5Pset_preserve

  Цель: при чтении или записи составных datatype, если место назначения частично инициализировано, а операция чтения/записи предназначена для инициализации других member, необходимо установить для этого свойства значение true.  В противном случае конвейер ввода-вывода считает целевые точки данных полностью неинициализированными.

  устарела: эта function устарела, поскольку она больше не имеет никакого эффекта; Сохранение field составных datatype теперь является основной function библиотеки HDF5.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1183)

  Источник: [H5Pdxpl.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1169) · [H5Ppublic.h:8292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8292) · [Адаптер LMX: document.lm2:52995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3e9a48fb1c37fc6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L46761)

  H5Pset_selection_io() устанавливает выбранный режим ввода-вывода selection_io_mode в списке свойств передачи dataset `plist_id.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_selection_io`](../../docs/core_catalog/bindings/document.lm2#L46761):**

  ```lm2
  document\hdf5\hdf5\H5Pset_selection_io(input_plist_id input_selection_io_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать для включения коллективного ввода-вывода с преобразованием type или для пользовательских VFD, которые поддерживают векторный или выборочный ввод-вывод.

  Значения, которые можно установить в `selection_io_mode`:
  это H5D_selection_io_mode_t_snip \click4more

  -------------------------------------------------------------------------
  function: H5Pset_selection_io

  Цель: установить выбранный режим ввода-вывода в списке свойств передачи dataset.

  Примечание. Библиотека может не выполнять ввод-вывод выбора, поскольку она запрашивает, если callback макета определяет, что это невозможно.

  Примечание. Библиотека может не выполнять ввод-вывод выбора, поскольку она запрашивает, если callback макета определяет, что это невозможно.  Подробности см. в H5Pget_no_selection_io_cause().

  При использовании с преобразованием type ввод-вывод выбора требует, чтобы buffer преобразования type (и фоновый buffer, если применимо) был достаточно большим, чтобы хранить все данные, участвующие в вводе-выводе. Для операций чтения библиотека будет использовать buffer чтения приложения в качестве buffer преобразования type, если type memory не меньше type файла, что устраняет необходимость в отдельном buffer преобразования type (фоновый buffer все равно может потребоваться).

  Для операций записи библиотека аналогичным образом будет использовать buffer записи в качестве buffer преобразования type, но только если используется H5Pset_modify_write_buf(), позволяющий библиотеке изменять содержимое buffer записи.

  с: 1.14.1

  </details>

  **Реализация C:** [H5Pdxpl.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2375)

  Источник: [H5Pdxpl.c:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2360) · [H5Ppublic.h:8574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8574) · [Адаптер LMX: document.lm2:46750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4e0ee7270c47c0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L47471)

  H5Pset_type_conv_cb() устанавливает определяемую пользователем callback преобразования datatype `op` в списке свойств передачи dataset \p dxpl_id

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_type_conv_cb`](../../docs/core_catalog/bindings/document.lm2#L47471):**

  ```lm2
  document\hdf5\hdf5\H5Pset_type_conv_cb(input_dxpl_id input_op input_operate_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter operate_data является pointer на определяемые пользователем входные данные для callback и будет передан в callback.

  callback `op` определяет действия, которые приложение должно предпринять в случае возникновения исключения во время преобразования datatype. Прототип function следующий:
  H5Tpublic.h H5T_conv_except_func_t_snip

  \callback_note

  -------------------------------------------------------------------------
  function: H5Pset_type_conv_cb

  Назначение: устанавливает callback пользователя для списка свойств передачи dataset.  Эта callback определяет, что пользователь хочет сделать, если во время преобразования datatype возникнет исключение.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1354)

  Источник: [H5Pdxpl.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1342) · [H5Ppublic.h:8321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8321) · [Адаптер LMX: document.lm2:47458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c3ca7201f92b1ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L47189)

  H5Pset_vlen_mem_manager() устанавливает диспетчер memory для выделения datatype переменной длины в H5Dread() и освобождает в H5Dvlen_reclaim().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_vlen_mem_manager`](../../docs/core_catalog/bindings/document.lm2#L47189):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vlen_mem_manager(input_plist_id input_alloc_func input_alloc_info input_free_func input_free_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `alloc_func` и `free_func` определяют используемые процедуры управления memory. Если пользователь определил собственные процедуры управления memory, `alloc_func` и/или free_func должны быть настроены на выполнение этих вызовов (т. е. имя процедуры используется в качестве значения parameter); если пользователь предпочитает использовать системные `malloc` и/или `free`, parameter `alloc_func` и \p free_func соответственно должны быть установлены на `NULL`.

  Прототипы этих определяемых пользователем function следующие:
  H5MMpublic.h H5MM_allocate_t_snip

  H5MMpublic.h H5MM_free_t_snip

  parameter `alloc_info` и `free_info` можно использовать для передачи любой необходимой информации в процедуры управления memory пользователя.

  Таким образом, если пользователь определил собственные подпрограммы управления memory, имена подпрограмм передаются в parameter \p alloc_func и `free_func`, а parameter пользовательских подпрограмм передаются в parameter `alloc_info` и `free_info`. Если пользователь желает использовать системные `malloc` и бесплатные function \c, для parameter `alloc_func` и/или `free_func` устанавливается значение `NULL`, а parameter `alloc_info` и `free_info` игнорируются.

  -------------------------------------------------------------------------
  function: H5Pset_vlen_mem_manager

  Назначение: Устанавливает пару выделенной/свободной memory для datatype VL.  Процедура выделения вызывается, когда данные считываются в новый array, а свободная процедура вызывается при вызове H5Treclaim.  alloc_info и free_info — это пользовательские parameter, которые передаются в function выделения и освобождения соответственно.  Чтобы сбросить function выделения/освобождения к настройкам по умолчанию для использования системных function malloc/free, вызовите эту подпрограмму с alloc_func и free_func, установленными в NULL.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdxpl.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1558)

  Источник: [H5Pdxpl.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-1541) · [H5Ppublic.h:8351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8351) · [Адаптер LMX: document.lm2:47170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04499cd5f28d9be4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Параметры коннектора и поиска типов

| Аргументы | Назначение и использование |
| --- | --- |
| `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `vol_id`, `vol_info`, `new_vol_id`, `new_vol_info`, `cap_flags`, `path` | VOL-коннектор и его настройки; path задаёт путь поиска уже именованного типа, cap_flags получает доступные возможности. |

- [`document\hdf5\H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L48377)

  H5Padd_merge_committed_dtype_path() добавляет путь `path`, который указывает на зафиксированный datatype, в текущий список предлагаемых путей, хранящихся в списке свойств копирования object plist_id. Поиск, описанный в следующем абзаце, эффективен только в том случае, если #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG включен в списке свойств копирования object с помощью H5Pset_copy_object().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Padd_merge_committed_dtype_path`](../../docs/core_catalog/bindings/document.lm2#L48377):**

  ```lm2
  document\hdf5\hdf5\H5Padd_merge_committed_dtype_path(input_plist_id input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При копировании зафиксированного datatype, dataset с зафиксированным datatype или object с атрибутом зафиксированного datatype поведение H5Ocopy() по умолчанию заключается в поиске соответствующего зафиксированного datatype:
  <ol>
  <li> Сначала выполните поиск по списку предложенных путей в списке свойств копии object. </li>
  <li> Затем, если совпадение не найдено, выполните поиск по всем зафиксированным datatype в целевом файле.
  </ol> Шаг 2 по умолчанию в этом процессе поиска можно изменить, установив callback (см. H5Pset_mcdt_search_cb()).

  Два datatype считаются равными, если их описания идентичны, аналогично H5Tequal(). Если какой-либо зафиксированный datatype имеет один или несколько атрибутов, то все атрибуты должны присутствовать в обоих зафиксированных datatype и быть идентичными. Два атрибута считаются идентичными, если их описание datatype, dataspace и значения необработанных данных совпадают. Однако если атрибут использует зафиксированный datatype, атрибуты этого зафиксированного datatype не будут сравниваться.

  Если совпадение найдено, H5Ocopy() выполнит в целевом файле следующее:
  Для зафиксированного datatype библиотека создаст жесткую ссылку на найденный datatype.
  Для dataset, использующего зафиксированный datatype, библиотека изменит скопированный dataset, чтобы использовать найденный зафиксированный datatype в качестве своего datatype.
  Для object с атрибутом зафиксированного datatype библиотека изменит атрибут скопированного object, чтобы использовать найденный зафиксированный datatype в качестве своего datatype.

  Если совпадение не найдено, H5Ocopy() выполнит в целевом файле следующее:
  Для зафиксированного datatype библиотека скопирует его, как и любой другой object, создавая в месте назначения именованный зафиксированный datatype. То есть библиотека создаст зафиксированный datatype, доступный в файле по уникальному пути.
  Для dataset, использующего зафиксированный datatype,
  Библиотека скопирует datatype как анонимный зафиксированный datatype и будет использовать его в качестве datatype dataset.
  Для object с атрибутом зафиксированного datatype библиотека скопирует datatype как анонимный зафиксированный datatype и будет использовать его в качестве datatype атрибута.

  Мотивация: H5Padd_merge_committed_dtype_path() предоставляет возможность переопределить поведение H5Ocopy() по умолчанию, когда
  #H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG установлен в списке свойств копирования object.
  H5Padd_merge_committed_dtype_path() — это механизм предложения путей поиска, в котором H5Ocopy() будет искать соответствующий зафиксированный datatype. Это может быть существенно быстрее, чем подход по умолчанию, заключающийся в поиске совпадений во всем целевом файле.

  Пример `Usage`: В этом примере к списку свойств копирования object добавляются два пути. H5Ocopy() выполнит поиск совпадений по двум предложенным путям, прежде чем искать все зафиксированные datatype в целевом файле.

  int main(void) { hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group2/committed_dset");
  H5Ocopy(...ocpypl_id...); ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  -------------------------------------------------------------------------
  function: H5Padd_merge_committed_dtype_path

  Цель: добавляет путь в список путей для поиска в целевом файле в первую очередь при объединении зафиксированных datatype во время H5Ocopy (т. е. при использовании flag H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG, установленного H5Pset_copy_object).  Если источник с именем datatype не найден в списке путей, созданных этой function, будет выполнен поиск по всему файлу.

  Использование: H5Padd_merge_committed_dtype_path(plist_id, path) hid_t plist_id;                 IN: Список свойств для копирования object const char *path;               IN: Путь для добавления в список.

  примечание: H5Padd_merge_committed_dtype_path() завершится ошибкой, если список свойств копии object недействителен.
  Также произойдет сбой, если при дублировании `path.` недостаточно memory.

  см.:
  с: 1.8.9

  </details>

  **Реализация C:** [H5Pocpypl.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-680)

  Источник: [H5Pocpypl.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-661) · [H5Ppublic.h:9710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9710) · [Адаптер LMX: document.lm2:48364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90e7be70fc7a9cf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L43645)

  H5Pfree_merge_committed_dtype_paths() очищает предложенные пути, хранящиеся в списке свойств копирования object. `plist_id.` Это предложенные пути, ранее установленные с помощью H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pfree_merge_committed_dtype_paths`](../../docs/core_catalog/bindings/document.lm2#L43645):**

  ```lm2
  document\hdf5\hdf5\H5Pfree_merge_committed_dtype_paths(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример `Usage`: В этом примере предлагаемый путь добавляется в список свойств копии object, копируется, очищается список, а затем добавляется новый предлагаемый путь в список для другой копии.

  int main(void) { hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");
  H5Ocopy(...ocpypl_id...);
  ...
  ...
  H5Pfree_merge_committed_dtype_paths(ocpypl_id);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group2/committed_dtypeB");
  H5Ocopy(...ocpypl_id...); ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()

  -------------------------------------------------------------------------
  function: H5Pfree_merge_committed_dtype_paths

  Цель: Освобождает и очищает список путей, созданных H5Padd_merge_committed_dtype_path.  Затем можно создать новый список, снова вызвав H5Padd_merge_committed_dtype_path.

  Использование: H5Pfree_merge_committed_dtype_paths(plist_id)
  hid_t plist_id;                 IN: Список свойств для копирования object.

  примечание: H5Pfree_merge_committed_dtype_paths() завершится ошибкой, если список свойств копии object недействителен.

  см.:
  с: 1.8.9

  </details>

  **Реализация C:** [H5Pocpypl.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-739)

  Источник: [H5Pocpypl.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-724) · [H5Ppublic.h:9825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9825) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_258ab2f880f6f733).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53867)

  H5Pget_mcdt_search_cb() извлекает определяемую пользователем callback и пользовательские данные, которые установлены с помощью H5Pset_mcdt_search_cb() в списке свойств копирования object plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L53867):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback будет возвращена в parameter `func`, а пользовательские данные будут возвращены в parameter `op_data.`.

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  примечание: H5Pget_mcdt_search_cb() завершится ошибкой, если список свойств копии object недействителен.

  см.:
  с: 1.8.9

  </details>

  **Реализация C:** [H5Pocpypl.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-829)

  Источник: [H5Ppublic.h:9901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9901) · [Адаптер LMX: document.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53855) · [H5Ppublic.h:9938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9938) · [Адаптер LMX: document.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_564b0df34feea6b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55847)

  H5Pget_vol_cap_flags() запрашивает текущую информацию о соединителе VOL для FAPL, чтобы получить flag возможностей для stack соединителей VOL, которые будут использоваться в операции открытия или создания файла, использующей этот FAPL.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pget_vol_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55847):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_cap_flags(input_plist_id input_cap_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pget_vol_cap_flags

  Цель: Запрашивает текущую информацию о соединителе VOL для FAPL, чтобы получить flag возможностей для stack соединителей VOL, которые будут использоваться в операции открытия или создания файла, использующей этот FAPL.

  Текущие flag возможностей:
  H5VL_CAP_FLAG_THREADSAFE — соединитель является потокобезопасным. H5VL_CAP_FLAG_ASYNC — соединитель выполняет операции асинхронно. H5VL_CAP_FLAG_NATIVE_FILES — соединитель создает собственный format файла.

  Примечание. Эта процедура поддерживает использование переменной среды среды HDF5_VOL_CONNECTOR для программного переопределения набора соединителей VOL для FAPL (с H5Pset_vol).

  Примечание. flag H5VL_CAP_FLAG_ASYNC можно проверить, чтобы узнать, поддерживаются ли асинхронные операции stack соединителей VOL.

  Примечание. Эта процедура поддерживает использование переменной среды HDF5_VOL_CONNECTOR для программного переопределения набора соединителей VOL для FAPL (с H5Pset_vol).

  Примечание. flag H5VL_CAP_FLAG_ASYNC можно проверить, чтобы узнать, поддерживаются ли асинхронные операции stack соединителей VOL.

  с: 1.14.0

  </details>

  **Реализация C:** [H5Pfapl.c:6204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6204)

  Источник: [H5Pfapl.c:6179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6179) · [H5Ppublic.h:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5491) · [Адаптер LMX: document.lm2:55836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d85fd4d326c85785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L54611)

  H5Pget_vol_id() возвращает идентификатор соединителя VOL `vol_id` для списка свойств доступа к файлу `plist_id.`. Этот идентификатор следует закрыть с помощью H5VLclose().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vol_id`](../../docs/core_catalog/bindings/document.lm2#L54611):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_id(input_plist_id input_vol_id)
  ```

  <a id="worked-capi_ca5e3244b7a679da"></a>
  **Пример на LMX · `H5Pget_vol_id`**

  Проверим ответ HDF5 после `H5Pget_vol_id`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_vol_id(plist_id vol_id)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pfapl.c:6097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6097)

  Источник: [H5Ppublic.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4165) · [Адаптер LMX: document.lm2:54601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54601) · [H5Ppublic.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4182) · [Адаптер LMX: document.lm2:54601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54601)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca5e3244b7a679da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L55193)

  H5Pget_vol_info() возвращает копию информации VOL `vol_info` для соединителя, указанного в списке свойств доступа к файлу plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_vol_info`](../../docs/core_catalog/bindings/document.lm2#L55193):**

  ```lm2
  document\hdf5\hdf5\H5Pget_vol_info(input_plist_id input_vol_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pfapl.c:6142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6142)

  Источник: [H5Ppublic.h:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4183) · [Адаптер LMX: document.lm2:55183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55183) · [H5Ppublic.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4200) · [Адаптер LMX: document.lm2:55183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef04b151d356ba27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L47208)

  H5Pset_mcdt_search_cb() позволяет приложению установить callback `func`, которая будет вызываться перед поиском в целевом файле соответствующего зафиксированного datatype. Процесс глобального поиска по умолчанию описан в H5Padd_merge_committed_dtype_path().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mcdt_search_cb`](../../docs/core_catalog/bindings/document.lm2#L47208):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mcdt_search_cb(input_plist_id input_func input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback должна соответствовать прототипу #H5O_mcdt_search_cb_t и возвращать инструкцию для одного из следующих действий:

  Продолжите поиск соответствующего зафиксированного datatype в файле назначения.
  Прекратите поиск соответствующего зафиксированного datatype.
  H5Ocopy() затем применит поведение по умолчанию для создания анонимного зафиксированного datatype.
  Прервите операцию копирования и выйдите из H5Ocopy().

  Мотивация: H5Pset_mcdt_search_cb() предоставляет средства для определения callback. Затем приложение может использовать этот callback, чтобы выполнить дополнительное действие перед поиском по умолчанию всех зафиксированных datatype в целевом файле или выполнить действие, которое заменяет поиск по умолчанию. Этот механизм предназначен для повышения производительности, когда глобальный поиск может занять много времени.

  Пример `Usage`: В этом примере определяется callback в списке свойств копирования object.

  static H5O_mcdt_search_ret_t
  mcdt_search_cb(void *_udata) { H5O_mcdt_search_ret_t action = *((H5O_mcdt_search_ret_t *)_udata);

  возврат (действие); }

  int main(void) { hid_t ocpypl_id = H5Pcreate(H5P_OBJECT_COPY);

  H5Pset_copy_object(ocpypl_id, H5O_COPY_MERGE_COMMITTED_DTYPE_FLAG);
  H5Padd_merge_committed_dtype_path(ocpypl_id, "/group/committed_dtypeA");

  action = H5O_MCDT_SEARCH_STOP;
  H5Pset_mcdt_search_cb(ocpypl_id, mcdt_search_cb, &action); H5Ocopy(...ocpypl_id...); ...
  ...
  }

  H5Ocopy()
  #H5O_mcdt_search_cb_t
  H5Padd_merge_committed_dtype_path()
  H5Pfree_merge_committed_dtype_paths()
  H5Pget_mcdt_search_cb()
  H5Pset_copy_object()
  H5Pset_mcdt_search_cb()
  `copying_committed`

  -------------------------------------------------------------------------
  function: H5Pset_mcdt_search_cb

  Цель: установить callback, когда соответствующий зафиксированный datatype не найден в списке путей, хранящихся в списке свойств копии object.
  H5Ocopy вызовет этот callback перед поиском всех зафиксированных datatype в пункте назначения.

  Использование: H5Pset_mcdt_search_cb(plist_id, H5O_mcdt_search_cb_t func, void *op_data)
  hid_t plist_id;                 IN: Список свойств для копирования object H5O_mcdt_search_cb_t func;      IN: callback void *op_data;      		IN: Пользовательские данные

  примечание: H5Pset_mcdt_search_cb() завершится ошибкой, если список свойств копии object недействителен.

  предупреждение: если return value callback приводит к прерыванию H5Ocopy(), целевой файл может остаться в противоречивом или поврежденном состоянии.

  см.:
  с: 1.8.9

  </details>

  **Реализация C:** [H5Pocpypl.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-784)

  Источник: [H5Pocpypl.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpypl.c&lang=ru#line-766) · [H5Ppublic.h:10032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10032) · [Адаптер LMX: document.lm2:47194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffd6160550b5b392).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51839)

  H5Pset_vol() устанавливает соединитель VOL `new_vol_id` для списка свойств доступа к файлу `plist_id`, используя информацию (optional) VOL  в new_vol_info.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_vol`](../../docs/core_catalog/bindings/document.lm2#L51839):**

  ```lm2
  document\hdf5\hdf5\H5Pset_vol(input_plist_id input_new_vol_id input_new_vol_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_vol

  Цель: установить соединитель файла VOL (VOL_ID) для списка свойств доступа к файлу (PLIST_ID).

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pfapl.c:6063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6063)

  Источник: [H5Pfapl.c:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-6051) · [H5Ppublic.h:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5471) · [Адаптер LMX: document.lm2:51827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51827)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49df97fd8599ac14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Классы, списки и остальные параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `name`, `size`, `pclass_id`, `value`, `cls_id`, `copy`, `close`, `prp_del` | Класс property list, имя/размер/значение свойства и callbacks его жизненного цикла. Default value используется при создании свойства. |

- [`document\hdf5\H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L43629)

  -------------------------------------------------------------------------- Имя H5Pclose
  Цель Процедура закрытия списка свойств. Использование herr_t H5Pclose(plist_id) hid_t plist_id; IN: Список свойств для закрытия Результат Возвращает неотрицательное значение в случае успеха, отрицательное в случае сбоя. описание Закрывает список свойств. Если для class списка свойств существует callback 'close', он вызывается перед уничтожением списка свойств. Если callback 'close' существуют для каких-либо отдельных свойств в списке свойств, они вызываются после callback class 'close'.

  **Форма вызова [`H5Pclose`](../../docs/core_catalog/bindings/document.lm2#L43629):**

  ```lm2
  document\hdf5\hdf5\H5Pclose(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5P.c:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1457)

  Источник: [H5P.c:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1435) · [H5Ppublic.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-625) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_648d2bc8c02e13c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L43636)

  -------------------------------------------------------------------------- NAME H5Pclose_class  Цель Закрыть class списка свойств. USAGE herr_t H5Pclose_class(cls_id) hid_t cls_id; IN: Список свойств class ID в class

  **Форма вызова [`H5Pclose_class`](../../docs/core_catalog/bindings/document.lm2#L43636):**

  ```lm2
  document\hdf5\hdf5\H5Pclose_class(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RETURNS Возвращает неотрицательное значение в случае успеха и отрицательное в случае неудачи.
  описание Освобождает memory и отключает class от иерархии class списка свойств.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5P.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1588)

  Источник: [H5P.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1569) · [H5Ppublic.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-643) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e1113bfb39ed298b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L43548)

  -------------------------------------------------------------------------- NAME Цель H5Pcopy Процедура копирования списка свойств или class USAGE hid_t H5Pcopy(id) hid_t id; IN: Список свойств или class ID для копирования RETURNS Успех: действительный список свойств ID в случае успеха (неотрицательный) Ошибка: H5I_INVALID_HID (отрицательное) описание Скопируйте список свойств или class и верните ID. Эта процедура вызывает callback class 'copy' после вызова любого callback свойства 'copy' (при условии, что все callback свойства 'copy' возвращаются успешно).

  **Форма вызова [`H5Pcopy`](../../docs/core_catalog/bindings/document.lm2#L43548):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5P.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-88)

  Источник: [H5P.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-66) · [H5Ppublic.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-660) · [Адаптер LMX: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43539)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3105c0ef8aae735b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L51743)

  H5Pcopy_prop() копирует свойство из одного списка свойств или class в другой.

  **Результат:** \herr_t

  **Форма вызова [`H5Pcopy_prop`](../../docs/core_catalog/bindings/document.lm2#L51743):**

  ```lm2
  document\hdf5\hdf5\H5Pcopy_prop(input_dst_id input_src_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если свойство копируется из одного class в другой, вся информация о свойстве сначала будет удалена из целевого class, а затем информация о свойстве будет скопирована из исходного class в целевой class.

  Если свойство копируется из одного списка в другой, свойство сначала будет удалено из списка назначения (генерируется вызов callback закрытия для свойства, если оно существует), а затем свойство копируется из исходного списка в список.
  список назначений (генерация вызова callback копирования для свойства, если таковой существует).

  Если свойство не существует в class или списке, этот вызов эквивалентен вызову H5Pregister() или H5Pinsert() (для class или списка, в зависимости от обстоятельств), и callback создания будет вызван в случае копирования свойства в список (если такой callback существует для свойства).

  ------------------------------------------------------------------------- NAME
  H5Pcopy_prop
  назначение
  Процедура копирования свойства из одного списка или class в другой USAGE
  herr_t H5Pcopy_prop(dst_id, src_id, name) hid_t dst_id;               IN: ID из целевого списка свойств или class hid_t src_id;               IN: ID из исходного списка свойств или class const char *name;           IN: Имя свойства для копирования RETURNS.
  Успех: неотрицательное значение.
  Неудача: отрицательное значение.
  описание Копирует свойство из одного списка свойств или class в другой.

  Если свойство копируется из одного class в другой, все свойство
  информация сначала будет удалена из целевого class, а затем информация о свойстве будет скопирована из исходного class в целевой class.

  Если свойство копируется из одного списка в другой список, который уже содержит это свойство, свойство сначала будет удалено из списка назначения (генерируется вызов callback 'del' для свойства, если таковой существует), а затем свойство копируется из исходного списка в список назначения (генерируется вызов
  callback 'copy' для свойства, если оно существует).

  Если свойство не существует в целевом class или списке, этот вызов эквивалентен вызову H5Pregister2 или H5Pinsert2 (для class или списка, в зависимости от ситуации), а callback 'create' будет вызван в случае копирования свойства в список (если такой callback существует для свойства).

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.6.0

  </details>

  **Реализация C:** [H5P.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1355)

  Источник: [H5P.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1316) · [H5Ppublic.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-677) · [Адаптер LMX: document.lm2:51733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51733)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d826394c0d4a9ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L42730)

  1.12.0 Был добавлен class списка свойств #H5P_VOL_INITIALIZE. 1.8.15 Для каждого class было добавлено имя class, возвращаемое функцией H5Pget_class_name(). Обновлен список возможных значений Фортрана. 1.8.0 В этом выпуске были добавлены следующие class списка свойств: #H5P_DATASET_ACCESS, #H5P_GROUP_CREATE, #H5P_GROUP_ACCESS, #H5P_DATATYPE_CREATE, #H5P_DATATYPE_ACCESS, #H5P_ATTRIBUTE_CREATE.

  **Форма вызова [`H5Pcreate`](../../docs/core_catalog/bindings/document.lm2#L42730):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate(input_cls_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME H5Pcreate Цель Процедура для создания нового списка свойств class списка свойств.
  USAGE
  hid_t H5Pcreate(cls_id)
  hid_t cls_id;       IN: Property list class create list from RETURNS Возвращает действительный список свойств ID в случае успеха, H5I_INVALID_HID в случае неудачи.
  описание Создает список свойств данного class.  Если для class списка свойств существует callback 'create', он вызывается перед
  список свойств передается обратно пользователю.  Если callback 'create' существуют для каких-либо отдельных свойств в списке свойств, они вызываются перед callback class 'create'.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5P.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-228)

  Источник: [H5P.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-205) · [H5Ppublic.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-713) · [Адаптер LMX: document.lm2:42722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42722)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c00e08f4144aae1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L48497)

  H5Pcreate_class() регистрирует новый class списка свойств в библиотеке.

  **Результат:** \hid_t{class списка свойств}

  **Форма вызова [`H5Pcreate_class`](../../docs/core_catalog/bindings/document.lm2#L48497):**

  ```lm2
  document\hdf5\hdf5\H5Pcreate_class(input_parent input_name input_create input_create_data input_copy input_copy_data input_close input_close_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pcreate_class() регистрирует новый class списка свойств в библиотеке. Новый class списка свойств может наследовать существующий class списка свойств `parent` или может быть производным от «пустого» class по умолчанию NULL. Новые class с унаследованными свойствами от существующих class не могут удалять эти существующие свойства, а только добавлять или удалять свои собственные свойства class. class списка свойств, определенные и поддерживаемые в дистрибутиве библиотеки HDF5, перечислены и кратко описаны в H5Pcreate(). function `create`, `copy`, `close`  вызываются, когда список свойств нового class создается, копируется или закрывается соответственно.

  H5Pclose_class() необходимо использовать для освобождения идентификатора class списка свойств, возвращаемого этой function.

  -------------------------------------------------------------------------- Имя
  H5Pcreate_class
   Цель Создать новый class списка свойств. Использование
  hid_t H5Pcreate_class(parent, name, cls_create, create_data,
  cls_close, close_data)
  hid_t parent;       IN: class списка свойств ID родительского class const char *name;   IN: Имя class, который мы создаем. H5P_cls_create_func_t cls_create;   IN: callback, которая вызывается, когда каждый список свойств в этом class
  создано.
  void *create_data;  IN: pointer на пользовательские данные для передачи callback создания class.

  H5P_cls_copy_func_t cls_copy;   IN: callback, вызываемая при копировании каждого списка свойств в этом class.
  void *copy_data;  IN: pointer на пользовательские данные для передачи callback копирования class. H5P_cls_close_func_t cls_close;     IN: callback, вызываемая при закрытии каждого списка свойств в этом class.
  void *close_data;   IN: pointer на пользовательские данные для передачи callback закрытия class.

  Результат Возвращает допустимый class списка свойств ID в случае успеха и H5I_INVALID_HID в случае неудачи.
  описание Выделяет memory и присоединяет class к иерархии class списка свойств. Глобальные переменные
  Комментарии, ошибки и допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-164)

  Источник: [H5P.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-129) · [H5Ppublic.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-837) · [Адаптер LMX: document.lm2:48472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22b3aa43a6a13bcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L42538)

  Учитывая описание двоичного списка свойств в buffer, H5Pdecode() реконструирует список свойств HDF5 и возвращает идентификатор нового списка свойств. Двоичное описание списка свойств кодируется с помощью H5Pencode().

  **Результат:** \hid_ti{object}

  **Форма вызова [`H5Pdecode`](../../docs/core_catalog/bindings/document.lm2#L42538):**

  ```lm2
  document\hdf5\hdf5\H5Pdecode(input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользователь несет ответственность за передачу правильного buffer.

  Идентификатор списка свойств, возвращаемый этой function, должен быть освобожден с помощью H5Pclose(), когда идентификатор больше не нужен, чтобы не возникло утечек ресурсов.

  --------------------------------------------------------------------------
  Имя
  Назначение H5Pdecode Подпрограмма API для декодирования списка свойств из двоичного buffer. Использование
  hid_t H5Pdecode(buf)
  void *buf;    IN: buffer, содержащий закодированный список Возвращаемое значение. Успех: ID нового object списка свойств.

  Ошибка: H5I_INVALID_HID (отрицательное) описание Декодирует список свойств из двоичного buffer. Содержимое buffer содержит значения соответствующих свойств plist. callback декодирования определенного свойства декодирует его значение из buffer и устанавливает его в список свойств. Глобальные переменные
  Комментарии, ошибки, предположения
  Свойства в списке свойств, которые не закодированы в сериализованной форме, сохраняют значения по умолчанию.
  примеры журнала изменений
  --------------------------------------------------------------------------

  Примечание. Некоторые свойства не могут быть закодированы и поэтому не будут доступны в списке декодированных свойств. Эти свойства обсуждаются в H5Pencode().

  с: 1.10.0

  </details>

  **Реализация C:** [H5P.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-858)

  Источник: [H5P.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-834) · [H5Ppublic.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:42529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3bb03368c0905dea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L54019)

  H5Pencode1() кодирует список свойств `plist_id` в двоичный buffer `buf.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pencode1`](../../docs/core_catalog/bindings/document.lm2#L54019):**

  ```lm2
  document\hdf5\hdf5\H5Pencode1(input_plist_id input_buf input_nalloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если требуемый размер buffer неизвестен, `buf` можно передать как NULL, и function установит требуемый размер buffer в `nalloc.`. Затем можно создать buffer и закодировать список свойств с помощью последующего вызова H5Pencode1().

  Если переданный buffer недостаточно велик для хранения закодированных свойств, можно ожидать, что вызов H5Pencode1() завершится ошибкой сегментации.

  Свойства, у которых нет callback кодирования, будут пропущены.
  В настоящее время не существует механизма регистрации callback кодирования для определяемого пользователем свойства, поэтому определяемые пользователем свойства в настоящее время не могут быть закодированы.

  Некоторые свойства невозможно закодировать, особенно свойства, зависящие от локального context.

  ------------------------------------------------------------------------- NAME Цель H5Pencode1 Процедура преобразования значений свойств в списке свойств в двоичный buffer USAGE
  herr_t H5Pencode1(plist_id, buf, nalloc)
  hid_t plist_id;         IN: Идентификатор списка свойств для кодирования void *buf: OUT: buffer для золотого закодированного списка size_t *nalloc;         IN/OUT: размер buffer, необходимый для кодирования plist. RETURNS Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Кодирует список свойств в двоичный buffer.

  Если buffer — NULL, тогда вызов установит размер, необходимый для кодирования plist в nalloc. В противном случае программа закодирует plist в buf. GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу H5Pencode2() или макроса H5Pencode().

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pdeprec.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-491)

  Источник: [H5Pdeprec.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-469) · [H5Ppublic.h:10378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10378) · [Адаптер LMX: document.lm2:54007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54007)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e7d0bbf501b7a161).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L54060)

  H5Pencode2() кодирует список свойств `plist_id` в двоичный buffer `buf` в соответствии с настройкой format файла, указанной в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pencode2`](../../docs/core_catalog/bindings/document.lm2#L54060):**

  ```lm2
  document\hdf5\hdf5\H5Pencode2(input_plist_id input_buf input_nalloc input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если требуемый размер buffer неизвестен, `buf` можно передать как NULL, и function установит требуемый размер buffer в `nalloc.`. Затем можно создать buffer и закодировать список свойств с помощью последующего вызова H5Pencode2().

  Если переданный buffer недостаточно велик для хранения закодированных свойств, можно ожидать, что вызов H5Pencode2() завершится ошибкой сегментации.

  Список свойств доступа к файлу `fapl_id` используется для управления кодировкой через свойство `libver_bounds`.
  (см. H5Pset_libver_bounds()). Если свойство `libver_bounds` отсутствует, function H5Pencode2() действует так, как если бы для свойства \a libver_bounds было установлено значение (#H5F_LIBVER_V18,
  #H5F_LIBVER_LATEST). (Функционально H5Pencode1() идентичен H5Pencode2() с `libver_bounds`, установленным в (#H5F_LIBVER_V18,
  #H5F_LIBVER_LATEST).) Свойства, не имеющие callback кодирования, будут пропущены.
  В настоящее время не существует механизма регистрации callback кодирования для определяемого пользователем свойства, поэтому определяемые пользователем свойства в настоящее время не могут быть закодированы.

  Некоторые свойства невозможно закодировать, особенно свойства, зависящие от локального context.

  Мотивация:
  Эта function была введена в HDF5-1.12  как часть изменения format `H5Sencode`, чтобы включить кодировку выбора bit 64 и выбор dataspace, привязанного к файлу.

  -------------------------------------------------------------------------- NAME Цель H5Pencode2 Процедура преобразования значений свойств в списке свойств в двоичный buffer. Кодирование значений свойств будет выполняться в соответствии с настройкой format файла в fapl_id.

  USAGE
  herr_t H5Pencode2(plist_id, buf, nalloc, fapl_id)
  hid_t plist_id;         IN: Identifier для списка свойств для кодирования void *buf: OUT: buffer для золотого закодированного списка size_t *nalloc; IN/OUT: размер buffer, необходимый для кодирования plist hid_t fapl_id;          IN: Список свойств доступа к файлу ID
  RETURNS
  Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Кодирует список свойств в двоичный buffer. Если buffer — NULL, тогда вызов установит размер, необходимый для кодирования plist в nalloc.

  В противном случае программа закодирует plist в buf. GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.12.0

  </details>

  **Реализация C:** [H5P.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-811)

  Источник: [H5P.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-786) · [H5Ppublic.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-909) · [Адаптер LMX: document.lm2:54045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6c848cdd7d35a39b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L43196)

  H5Pequal() сравнивает два списка или class свойств, чтобы определить, равны ли они друг другу.

  **Результат:** \htri_t

  **Форма вызова [`H5Pequal`](../../docs/core_catalog/bindings/document.lm2#L43196):**

  ```lm2
  document\hdf5\hdf5\H5Pequal(input_id1 input_id2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Либо оба `id1` и `id2` должны быть списками свойств, либо оба должны быть class; сравнение списка с class является ошибкой.

  ------------------------------------------------------------------------- Имя Цель H5Pequal Процедура запроса равенства двух списков свойств или двух class свойств Использование
  htri_t H5Pequal(id1, id2) hid_t id1;         IN: список свойств или class ID для сравнения.
  hid_t id2;         IN: список свойств или class ID для сравнения Результат.
  Успех: true, если равно, false, если не равно
  Ошибка: отрицательное описание. Определяет, равны ли два списка свойств или два class свойств.

  Глобальные переменные
  комментарии, ошибки, предположения примеры доработки история изменений
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1002)

  Источник: [H5P.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-981) · [H5Ppublic.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-963) · [Адаптер LMX: document.lm2:43188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43188)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_14ff1ef5a7afaecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L48360)

  H5Pexist() определяет, существует ли свойство в списке свойств или class.

  **Результат:** \htri_t

  **Форма вызова [`H5Pexist`](../../docs/core_catalog/bindings/document.lm2#L48360):**

  ```lm2
  document\hdf5\hdf5\H5Pexist(input_plist_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME H5Pexist Цель Процедура запроса существования свойства в object свойства.
  USAGE
  htri_t H5P_exist(id, имя) hid_t id;           IN: object свойства ID для проверки const char *name;   IN: имя свойства, которое необходимо проверить на наличие RETURNS.
  Успех: положительный, если свойство существует в object свойства, ноль, если свойство не существует.
  Ошибка: описание отрицательного значения
  Эта процедура проверяет, существует ли свойство в списке свойств или class.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-689)

  Источник: [H5P.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-666) · [H5Ppublic.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-983) · [Адаптер LMX: document.lm2:48351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4eb7059e5eba4337).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50853)

  H5Pget() извлекает копию значения свойства в списке свойств. Если для этого свойства зарегистрирована подпрограмма callback `get`, копия значения свойства сначала будет передана в эту подпрограмму, и любые изменения в копии значения будут использоваться при возврате значения свойства из этой подпрограммы.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget`](../../docs/core_catalog/bindings/document.lm2#L50853):**

  ```lm2
  document\hdf5\hdf5\H5Pget(input_plist_id input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту процедуру можно вызвать для свойств нулевого размера со значением, установленным на NULL. Подпрограмма `get` будет вызвана со значением NULL, если callback существует.

  Имя свойства должно существовать, иначе эта процедура завершится ошибкой.

  Если процедура callback `get` возвращает ошибку, `value` не будет изменен.

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1245)

  Источник: [H5Ppublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:50840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50840) · [H5Ppublic.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1032) · [Адаптер LMX: document.lm2:50840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_713ed1b627359a10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L43554)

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

  **Форма вызова [`H5Pget_class`](../../docs/core_catalog/bindings/document.lm2#L43554):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME
  H5Pget_class
   Цель Процедура запроса class списка универсальных свойств USAGE
  hid_t H5Pget_class(plist_id)
  hid_t plist_id;         IN: Список свойств для запроса RETURNS
  Успех: ID object class.
  Ошибка: H5I_INVALID_HID (отрицательное) описание Эта процедура извлекает class из списка свойств.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения Измените имя этой function на H5Pget_class (и удалите старый H5Pget_class), примеры, ревизия LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5P.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-893)

  Источник: [H5P.c:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-872) · [H5Ppublic.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1033) · [Адаптер LMX: document.lm2:43539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43539)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00d70399d9c5af5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L43535)

  ------------------------------------------------------------------------- NAME H5Pget_class_name function Процедура для запроса имени class списка универсальных свойств USAGE char *H5Pget_class_name(pclass_id) hid_t pclass_id; IN: Property class для запроса RETURNS Успех: pointer на выделенную string, содержащую имя class. Ошибка: NULL описание Эта процедура извлекает имя class списка универсальных свойств. Для успешных вызовов pointer на имя должен быть освобожден пользователем.

  **Форма вызова [`H5Pget_class_name`](../../docs/core_catalog/bindings/document.lm2#L43535):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_name(input_pclass_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5P.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1499)

  Источник: [H5P.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1478) · [H5Ppublic.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1096) · [Адаптер LMX: document.lm2:43526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43526)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2edbbc46d1dc2f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L43522)

  ------------------------------------------------------------------------- NAME H5Pget_class_parent function для запроса родительского class универсального class свойств USAGE hid_t H5Pget_class_parent(pclass_id) hid_t pclass_id; IN: Property class для запроса RETURNS Успех: ID object родительского class Ошибка: H5I_INVALID_HID (отрицательное) описание Эта процедура получает ID для родительский class class свойств.

  **Форма вызова [`H5Pget_class_parent`](../../docs/core_catalog/bindings/document.lm2#L43522):**

  ```lm2
  document\hdf5\hdf5\H5Pget_class_parent(input_pclass_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5P.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1538)

  Источник: [H5P.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1518) · [H5Ppublic.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1240) · [Адаптер LMX: document.lm2:43513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb571e30a8640091).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54943)

  cache метаданных библиотеки довольно консервативен в отношении хранения метаданных object HDF5 (заголовков object, structure index фрагментов и т. д.), что может привести к увеличению размера cache, что приведет к нехватке memory в приложении или системе. Если свойство "evict on close" включено, все метаданные object будут немедленно удалены из cache, если на него не ссылается какой-либо другой открытый object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L54943):**

  ```lm2
  document\hdf5\hdf5\H5Pget_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительные сведения о поведении см. в H5Pset_evict_on_close().

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4968)

  Источник: [H5Ppublic.h:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3601) · [Адаптер LMX: document.lm2:54931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54931) · [H5Ppublic.h:3627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3627) · [Адаптер LMX: document.lm2:54931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54931)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9aa4dc8c74086344).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55598)

  H5Pget_gc_references() возвращает текущее значение свойства ссылок на garbage collection из указанного списка свойств доступа к файлу. Свойство ссылок на garbage collection устанавливается с помощью H5Pset_gc_references().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_gc_references`](../../docs/core_catalog/bindings/document.lm2#L55598):**

  ```lm2
  document\hdf5\hdf5\H5Pget_gc_references(input_fapl_id input_gc_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.2.0

  </details>

  **Реализация C:** [H5Pfapl.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2451)

  Источник: [H5Ppublic.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3776) · [Адаптер LMX: document.lm2:55586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55586) · [H5Ppublic.h:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3797) · [Адаптер LMX: document.lm2:55586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_48e741a67295ff8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55424)

  H5Pget_map_iterate() возвращает подсказки по итерации карты, `key_prefetch_size` и `key_alloc_size`, как установлено H5Pset_map_iterate_hints().

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L55424):**

  ```lm2
  document\hdf5\hdf5\H5Pget_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pmapl.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=ru#line-182)

  Источник: [H5Ppublic.h:9260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9260) · [Адаптер LMX: document.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55413) · [H5Ppublic.h:9278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9278) · [Адаптер LMX: document.lm2:55413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ebba2436f9c4161).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53142)

  field structure #H5AC_cache_config_t показаны ниже: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53142):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pget_mdc_config() получает исходную конфигурацию cache метаданных, содержащуюся в списке свойств доступа к файлу, и загружает ее в instance #H5AC_cache_config_t, на который указывает parameter `config_ptr`. Эта конфигурация используется при открытии файла.

  Обратите внимание, что field версии \TText{*config_ptr} должно быть инициализировано; это позволяет библиотеке поддерживать более ранние версии structure #H5AC_cache_config_t.

  Подробную информацию о возвращаемых данных конфигурации см. в обзоре cache метаданных в разделе специальных тем руководства пользователя. Если вы не прочитали и не поняли эту документацию, результаты этого вызова не будут иметь особого смысла.

  Примечание. Направление `in` применяется только к field `H5AC_cache_config_t`.version. Все остальные field являются parameter `out`.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfapl.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2369)

  Источник: [H5Ppublic.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3829) · [Адаптер LMX: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53131) · [H5Ppublic.h:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3866) · [Адаптер LMX: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f67dd3749cf6ea3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53168)

  H5Pget_mdc_image_config() извлекает значения изображений cache метаданных в `config_ptr` для списка свойств доступа к файлу, указанного в \p plist_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53168):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_image_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #H5AC_cache_image_config_t определяется следующим образом:
  H5ACpublic.h H5AC_cache_image_config_t_snip \click4more

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2285)

  Источник: [H5Ppublic.h:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3867) · [Адаптер LMX: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53158) · [H5Ppublic.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3887) · [Адаптер LMX: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7ac5f3e548e60a28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L55129)

  cache метаданных — это центральная часть библиотеки HDF5, с помощью которой происходит чтение и запись всех метаданных файла. Метаданные файла обычно невидимы для пользователя и используются библиотекой для таких целей, как поиск и индексирование данных. Метаданные файла не следует путать с метаданными пользователя, которые состоят из атрибутов, созданных пользователями и прикрепленных к object HDF5, таким как dataset, с помощью вызовов H5A API .

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L55129):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mdc_log_options(input_plist_id input_is_enabled input_location input_location_size input_start_on_access)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за сложности cache была создана function трассировки/регистрации, которую разработчики HDF5 могут использовать для отладки и анализа производительности. function, управляющие этой функциональностью, обычно будут полезны очень ограниченному числу разработчиков за пределами группы HDF. function были задокументированы, чтобы помочь пользователям создавать журналы, которые можно отправлять с отчетами об ошибках.

  Управление функциональностью журнала является простым. Ведение журнала включается с помощью function H5Pset_mdc_log_options(), которая изменяет список свойств доступа к файлу, используемый для открытия или создания файла. Эта function имеет flag, определяющий, начинается ли ведение журнала при открытии файла или начинается в состоянии паузы. Сообщения журнала затем можно контролировать с помощью function H5Fstart_mdc_logging() / H5Fstop_mdc_logging()
  . H5Pget_mdc_log_options() можно использовать для проверки списка свойств доступа к файлу, а H5Fget_mdc_logging_status() вернет текущее состояние flag журналирования.

  format журнала описан в документе \ref_rfc20140224.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4670)

  Источник: [H5Ppublic.h:3888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3888) · [Адаптер LMX: document.lm2:55111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55111) · [H5Ppublic.h:3931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-3931) · [Адаптер LMX: document.lm2:55111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7a4b4909785621e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53971)

  H5Pget_mpi_params() получает коммуникатор MPI и информацию, хранящуюся в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L53971):**

  ```lm2
  document\hdf5\hdf5\H5Pget_mpi_params(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pfapl.c:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5290)

  Источник: [H5Ppublic.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5658) · [Адаптер LMX: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53950) · [H5Ppublic.h:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5673) · [Адаптер LMX: document.lm2:53950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_913b6d730899f946).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L55345)

  H5Pget_nprops() извлекает количество свойств в списке свойств или class списка свойств.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_nprops`](../../docs/core_catalog/bindings/document.lm2#L55345):**

  ```lm2
  document\hdf5\hdf5\H5Pget_nprops(input_id input_nprops)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `id` является идентификатором списка свойств, текущее количество свойств в списке возвращается в `nprops.`.

  Если `id` является идентификатором class списка свойств, количество зарегистрированных свойств в class возвращается в `nprops.`.

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-948)

  Источник: [H5Ppublic.h:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1256) · [Адаптер LMX: document.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55336) · [H5Ppublic.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1278) · [Адаптер LMX: document.lm2:55336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ac8eaa182438d72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L55090)

  H5Pget_obj_track_times() запрашивает список свойств создания object `plist_id`, чтобы определить, записывается ли время object.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L55090):**

  ```lm2
  document\hdf5\hdf5\H5Pget_obj_track_times(input_plist_id input_track_times)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `track_times` возвращается как 1, время записывается; если `track_times` возвращается как 0, время не записывается.

  Данные о времени можно получить с помощью H5Oget_info(), который вернет их в структуре #H5O_info_t.

  Если время не отслеживается, при запросе оно будет сообщено следующим образом: 12:00 AM UDT, Jan. 1, 1970

  Для дальнейшего обсуждения см. H5Pset_obj_track_times().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-418)

  Источник: [H5Ppublic.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2222) · [Адаптер LMX: document.lm2:55079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55079) · [H5Ppublic.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2253) · [Адаптер LMX: document.lm2:55079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8e38660327e8a10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L51326)

  H5Pget_size() получает размер значения свойства в byte. Эта function работает как со списками свойств, так и с class свойств.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_size`](../../docs/core_catalog/bindings/document.lm2#L51326):**

  ```lm2
  document\hdf5\hdf5\H5Pget_size(input_id input_name input_size)
  ```

  <a id="worked-capi_5ef8c4fc68de0889"></a>
  **Пример на LMX · `H5Pget_size`**

  Проверим ответ HDF5 после `H5Pget_size`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Pget_size(id name size)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допускаются свойства нулевого размера, которые возвращают 0.

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-747)

  Источник: [H5Ppublic.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1279) · [Адаптер LMX: document.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51314) · [H5Ppublic.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1299) · [Адаптер LMX: document.lm2:51314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ef8c4fc68de0889).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55977)

  H5Pget_version() извлекает информацию о версии различных object для списка свойств создания файла. Любые parameter pointer, передаваемые как NULL, не запрашиваются.

  **Результат:** \herr_t

  **Форма вызова [`H5Pget_version`](../../docs/core_catalog/bindings/document.lm2#L55977):**

  ```lm2
  document\hdf5\hdf5\H5Pget_version(input_plist_id input_boot input_freelist input_stab input_shhdr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.6.4 `boot`, `freelist`, `stab`, `shhdr` type parameter изменены на unsigned.

  устарел: устарел в пользу function H5Fget_info().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Pdeprec.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-442)

  Источник: [H5Ppublic.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10535) · [Адаптер LMX: document.lm2:55964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55964) · [H5Ppublic.h:10562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10562) · [Адаптер LMX: document.lm2:55964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55964)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec7825f4521bfa1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L51503)

  H5Pinsert1() создает новое свойство в списке свойств. Свойство будет существовать только в этом списке свойств и копиях, сделанных из него.

  **Результат:** \herr_t

  **Форма вызова [`H5Pinsert1`](../../docs/core_catalog/bindings/document.lm2#L51503):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert1(input_plist_id input_name input_size input_value input_prp_set input_prp_get input_prp_delete input_prp_copy input_prp_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начальное значение свойства должно быть указано в `value`, и значение свойства будет установлено соответствующим образом.

  Имя свойства еще не должно существовать в этом списке, иначе эта процедура завершится ошибкой.

  Подпрограммам callback `prp_set` и `prp_get` можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств. Значение по умолчанию свойства нулевого размера может быть установлено как NULL. Их можно использовать для обозначения
  наличие или отсутствие той или иной информации.

  Подпрограмма `prp_set` вызывается перед копированием нового значения в свойство. callback #H5P_prp_set_func_t определена как #H5P_prp_cb2_t.
  Процедура `prp_set` может изменить устанавливаемый pointer значения, и эти изменения будут использоваться при установке значения свойства.
  Если подпрограмма `prp_set` возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма `set` возвращает значение ошибки. Для получения начального значения будет вызвана процедура `prp_set`.

  Примечание. callback `prp_set` может быть полезна для проверки диапазона значения, установленного для свойства, или может выполнять некоторое преобразование или перевод набора значений. callback `prp_get` затем отменит преобразование или перевод.
  Один callback `prp_get` или `prp_set` может обрабатывать несколько свойств, выполняя различные действия на основе имени свойства или других свойств в списке свойств.

  Подпрограмма `prp_get` вызывается, когда значение извлекается из значения свойства. callback #H5P_prp_get_func_t определена как #H5P_prp_cb2_t.

  Подпрограмма `prp_get` может изменить значение, возвращаемое запросом, и эти изменения будут сохранены. Если подпрограмма `prp_get` возвращает отрицательное значение, подпрограмма запроса возвращает значение ошибки.

  Процедура `prp_delete` вызывается при удалении свойства из списка свойств. #H5P_prp_delete_func_t
  callback определяется как #H5P_prp_cb2_t.

  Подпрограмма `prp_copy` вызывается, когда новый список свойств с этим свойством создается с помощью операции `prp_copy`.
  callback #H5P_prp_copy_func_t определяется как
  #H5P_prp_cb1_t.

  Процедура `prp_copy` может изменить устанавливаемое значение, и эти изменения будут сохранены как новое значение свойства. Если подпрограмма prp_copy возвращает отрицательное значение, новое значение свойства
  не копируется в свойство, и подпрограмма prp_copy возвращает значение ошибки.

  Подпрограмма `prp_close` вызывается, когда закрывается список свойств с этим свойством.
  callback #H5P_prp_close_func_t определяется как
  #H5P_prp_cb1_t.

  Подпрограмма `prp_close` может изменить переданное значение, это значение не используется библиотекой при завершении процедуры закрытия. Если подпрограмма `prp_close` возвращает отрицательное значение, подпрограмма списка свойств `prp_close` возвращает значение ошибки.
  но список недвижимости все еще закрыт.

  Примечание. Для временных object списка свойств не существует процедуры callback `prp_create`; Предполагается, что для начального значения уже выполнены все необходимые настройки.

  #H5P_prp_cb1_t выглядит следующим образом:
  это H5P_prp_cb1_t_snip

  #H5P_prp_cb2_t выглядит следующим образом:
  эта процедура H5P_prp_cb2_t_snip

  --------------------------------------------------------------------------
  Имя
  H5Pinsert1
  Назначение
  Предназначена для вставки нового свойства в список свойств. Использование
  herr_t H5Pinsert1(plist, name, size, value, prp_set, prp_get, prp_close)
  hid_t plist; IN: список свойств, к которому нужно добавить свойство
  const char *name;       IN: Имя добавляемого свойства
  size_t size;            IN: Размер свойства в byte. void *value;            IN: pointer на значение свойства. H5P_prp_set_func_t prp_set; IN: function, pointer на callback набора свойств.

  H5P_prp_get_func_t prp_get; IN: function, pointer на callback свойства. H5P_prp_delete_func_t prp_delete; IN: function, pointer на callback удаления свойства. H5P_prp_copy_func_t prp_copy; IN: function, pointer на callback копирования свойства.

  H5P_prp_compare_func_t prp_cmp; IN: function pointer на callback сравнения свойств
  H5P_prp_close_func_t prp_close; IN: function pointer на callback закрытия свойства Результат Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Вставляет временное свойство в список свойств. Свойство будет существовать только в этом object списка свойств. Имя свойства еще не должно существовать.

  Значение должно быть указано, если свойство не имеет нулевого размера. Для любой из процедур callback можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств.  Их можно использовать в качестве flag, указывающих наличие или отсутствие определенной части информации.  pointer 'value' для свойства нулевого размера может быть установлен в NULL.  callback свойства 'close' вызывается для свойств нулевого размера, но callback 'set' и 'get' никогда не вызываются.

  callback 'set' вызывается перед копированием нового значения в свойство. H5P_prp_set_func_t определяется как:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID изменяемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения свойства. void *new_value;    IN/OUT: Значение, устанавливаемое для свойства. Процедура 'set' может изменить устанавливаемое значение, и эти изменения будут сохранены как значение свойства.

  Если подпрограмма 'set' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма установки списка свойств возвращает значение ошибки.

  callback 'get' вызывается перед получением значения из свойства. H5P_prp_get_func_t определяется как:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  где parameter callback:
  hid_t prop_id;      IN: ID запрашиваемого списка свойств.
  const char *name;   IN: имя запрашиваемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение, извлекаемое для свойства. Подпрограмма 'get' может изменить извлекаемое значение, и эти изменения будут возвращены вызывающей function.

  Если подпрограмма 'get' возвращает отрицательное значение, возвращается значение свойства, а подпрограмма получения списка свойств возвращает значение ошибки.

  callback 'delete' вызывается, когда свойство удаляется из списка свойств. H5P_prp_delete_func_t определяется как:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID списка свойств, из которого свойство удалено.
  const char *name;   IN: имя удаляемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение удаляемого свойства.

  Подпрограмма 'delete' может изменить переданное значение, но это значение не используется библиотекой при возврате из подпрограммы 'delete'. Если подпрограмма 'delete' возвращает отрицательное значение, удаление списка свойств
  подпрограмма возвращает значение ошибки, но свойство все равно удаляется.

  callback 'copy' вызывается при копировании списка свойств с этим свойством.  H5P_prp_copy_func_t определяется как:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: имя копируемого свойства.
  size_t size;        IN: Размер значения свойства.
  void *value;        IN: значение копируемого свойства.
  Подпрограмма 'copy' может изменить копируемое значение, и эти изменения будут сохранены как значение свойства.  Если процедура 'copy' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а процедура копирования списка свойств возвращает значение ошибки.

  callback 'compare' вызывается, когда список свойств с этим свойством сравнивается с другим списком свойств.  H5P_prp_compare_func_t — это
  определяется как:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size); где parameter callback:
  const void *value1; IN: значение первого сравниваемого свойства.
  const void *value2; IN: значение второго сравниваемого свойства.
  size_t size;        IN: размер значения свойства. Подпрограмма 'compare' не может изменять сравниваемые значения.
  Подпрограмма 'compare' должна возвращать положительное значение, если VALUE1 больше, чем VALUE2, отрицательное значение, если VALUE2 больше, чем VALUE1, и ноль, если VALUE1 и VALUE2 равны.

  callback 'close' вызывается, когда список свойств с этим свойством уничтожается. H5P_prp_close_func_t определяется как:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: название закрываемого object.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение закрываемого property. Подпрограмма 'close' может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма 'close' возвращает управление.

  Если подпрограмма 'close' возвращает отрицательное значение, список свойств закрывается.
  подпрограмма возвращает значение ошибки, но список свойств все еще закрыт.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения callback 'set' может быть полезна для проверки диапазона значения, устанавливаемого для свойства, или может выполнять некоторое преобразование/перевод набора значений.  callback 'get' затем [вероятно] отменит преобразование и т. д. Один callback 'get' или 'set' может обрабатывать несколько свойств, выполняя различные действия на основе свойства.
  имя или другие свойства в списке свойств.

  Для временных object списка свойств не существует процедуры callback 'create'; предполагается, что для начального значения уже выполнены все необходимые настройки.

  Я хотел бы сказать "the property list is not closed", когда процедура 'close' завершается сбоем, но я не думаю, что это возможно из-за того, что другие свойства в списке успешно закрываются и удаляются из списка свойств.  Я полагаю, что можно было бы просто удалить свойства, которые имеют
  успешные callback 'close', но меня не устраивают последствия висящего вокруг искаженного, незакрываемого списка свойств... Есть комментарии? -QAK

  примеры ревизии LOG
  --------------------------------------------------------------------------

  устарела: Начиная с HDF5-1.8 , эта function устарела в пользу H5Pinsert2() или макроса H5Pinsert().

  с: 1.4.0

  </details>

  **Реализация C:** [H5Pdeprec.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-395)

  Источник: [H5Pdeprec.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-255) · [H5Ppublic.h:10264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10264) · [Адаптер LMX: document.lm2:51474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0c50e7c11ff669b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L51469)

  H5Pinsert2() создает новое свойство в списке свойств. Свойство будет существовать только в этом списке свойств и копиях, сделанных из него.

  **Результат:** \herr_t

  **Форма вызова [`H5Pinsert2`](../../docs/core_catalog/bindings/document.lm2#L51469):**

  ```lm2
  document\hdf5\hdf5\H5Pinsert2(input_plist_id input_name input_size input_value input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начальное значение свойства должно быть указано в `value`, и значение свойства будет установлено соответствующим образом.

  Имя свойства еще не должно существовать в этом списке, иначе эта процедура завершится ошибкой.

  Подпрограммам callback `set` и `get` можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств. Значение по умолчанию свойства нулевого размера может быть установлено как NULL. Их можно использовать для обозначения
  наличие или отсутствие той или иной информации.

  Подпрограмма `set` вызывается перед копированием нового значения в свойство. callback #H5P_prp_set_func_t определяется следующим образом:
  это H5P_prp_cb2_t_snip

  parameter callback определяются следующим образом:
  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор списка свойств,
  модифицированный</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя изменяемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: pointer на новый pointer значения для изменяемого свойства</td>
  </tr>
  </table>

  Процедура `set` может изменить устанавливаемый pointer значения, и эти изменения будут использоваться при установке значения свойства.
  Если подпрограмма `set` возвращает отрицательное значение, новое свойство
  значение не копируется в свойство, и подпрограмма `set` возвращает значение ошибки. Для получения начального значения будет вызвана процедура `set`.

  Примечание. callback `set` может быть полезна для проверки диапазона значения, установленного для свойства, или может выполнять некоторое преобразование или перевод набора значений. callback `get` затем отменит преобразование или перевод.
  Один callback `get` или `set` может обрабатывать несколько
  свойства, выполняя различные действия в зависимости от имени свойства или других свойств в списке свойств.

  Подпрограмма `get` вызывается, когда значение извлекается из значения свойства. callback #H5P_prp_get_func_t определяется следующим образом:

  это H5P_prp_cb2_t_snip

  parameter вышеуказанной callback:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор запрашиваемого списка свойств</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя запрашиваемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t  size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void *  value}</td>
  <td>IN: Значение возвращаемого свойства</td>
  </tr>
  </table>

  Процедура `get` может изменить значение, возвращаемое из запроса, и эти изменения будут сохранены. Если `get`
  подпрограмма возвращает отрицательное значение, подпрограмма запроса возвращает значение ошибки.

  Процедура `prp_del` вызывается при удалении свойства из списка свойств. callback #H5P_prp_delete_func_t определяется следующим образом:

  это H5P_prp_cb2_t_snip

  parameter вышеуказанной callback:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор списка свойств, которым является свойство.
  удаляется из</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя свойства в списке</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: Значение удаляемого свойства</td>
  </tr>
  </table>

  Процедура `prp_del` может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма `prp_del` возвращает значение. Если подпрограмма `prp_del` возвращает отрицательное значение,
  процедура списка свойств `prp_del` возвращает значение ошибки, но свойство все равно удаляется.

  Подпрограмма `copy` вызывается, когда новый список свойств с этим свойством создается с помощью операции `copy`.

  callback #H5P_prp_copy_func_t определяется следующим образом:

  это H5P_prp_cb1_t_snip

  parameter вышеуказанной callback:
  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя копируемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: Значение копируемого свойства</td>
  </tr>
  </table>

  Процедура `copy` может изменить устанавливаемое значение, и эти изменения будут сохранены как новое значение свойства. Если процедура копирования возвращает отрицательное значение, новое значение свойства
  не копируется в свойство, и процедура копирования возвращает значение ошибки.

  Подпрограмма `compare` вызывается, когда список свойств с этим свойством сравнивается с другим списком свойств с тем же свойством.

  callback #H5P_prp_compare_func_t определяется как
  следует:

  это H5P_prp_compare_func_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const void * value1}</td>
  <td>IN: Значение первого свойства для сравнения</td>
  </tr>
  <tr>
  <td>\TText{const void * value2}</td>
  <td>IN: Значение второго свойства для сравнения Compare</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в byte</td>
  </tr>
  </table>

  Процедура `compare` не может изменять значения. Подпрограмма `compare` должна возвращать положительное значение, если `value1` больше, чем `value2`, и отрицательное значение, если `value2` больше, чем
  value1, и ноль, если `value1` и `value2` равны.

  Подпрограмма `close` вызывается, когда закрывается список свойств с этим свойством.

  callback #H5P_prp_close_func_t определяется следующим образом:
  это H5P_prp_cb1_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя свойства в списке</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: Значение для закрываемого свойства</td>
  </tr>
  </table>

  Процедура `close` может изменить переданное значение, это значение не используется библиотекой при завершении процедуры закрытия. Если подпрограмма `close` возвращает отрицательное значение,
  процедура списка свойств `close` возвращает значение ошибки, но список свойств все еще закрыт.

  Примечание. Для временных object списка свойств не существует процедуры callback `create`; Предполагается, что для начального значения уже выполнены все необходимые настройки.

  -------------------------------------------------------------------------- Имя Назначение H5Pinsert2 Процедура для вставки нового свойства в список свойств.

  Использование
  herr_t H5Pinsert2(plist, name, size, value, prp_set, prp_get, prp_close)
  hid_t plist; IN: Список свойств для добавления свойства в const char *name; IN: Имя свойства для добавления size_t size; IN: Размер свойства в byte void *value; IN: pointer на значение свойства H5P_prp_set_func_t prp_set; IN: Function pointer на callback набора свойств H5P_prp_get_func_t prp_get; IN: Function pointer на callback свойства
  H5P_prp_delete_func_t prp_delete; IN: Function pointer на callback удаления свойства H5P_prp_copy_func_t prp_copy; IN: Function pointer на callback копирования свойства H5P_prp_compare_func_t prp_cmp; IN: Function pointer на callback сравнения свойств H5P_prp_close_func_t prp_close; IN: Function pointer на callback закрытия свойства Результат Возвращает неотрицательное значение в случае успеха и отрицательное в случае неудачи.
  описание Вставляет временное свойство в список свойств.

  Свойство будет существовать только в этом object списка свойств. Имя свойства еще не должно существовать. Значение должно быть указано, если свойство не имеет нулевого размера.

  Для любой из процедур callback можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств.  Их можно использовать в качестве flag, указывающих наличие или отсутствие определенной части информации.  pointer 'value' для свойства нулевого размера может быть установлен в NULL.  callback свойства 'close':
  вызывается для свойств нулевого размера, но callback 'set' и 'get' никогда не вызываются.

  callback 'set' вызывается перед копированием нового значения в свойство. H5P_prp_set_func_t определяется как:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID изменяемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения свойства. void *new_value;    IN/OUT: Значение, устанавливаемое для свойства. Подпрограмма 'set' может изменить устанавливаемое значение, и эти изменения будут сохранены как значение свойства.

  Если подпрограмма 'set' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма установки списка свойств возвращает значение ошибки.

  callback 'get' вызывается перед получением значения из свойства. H5P_prp_get_func_t определяется как:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID запрашиваемого списка свойств.
  const char *name;   IN: имя запрашиваемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение, извлекаемое для свойства. Подпрограмма 'get' может изменить извлекаемое значение, и эти изменения будут возвращены вызывающей function.

  Если подпрограмма 'get' возвращает отрицательное значение, возвращается значение свойства, а подпрограмма получения списка свойств возвращает значение ошибки.

  callback 'delete' вызывается, когда свойство удаляется из списка свойств. H5P_prp_delete_func_t определяется как:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  где parameter callback:
  hid_t prop_id;      IN: ID списка свойств, из которого свойство удалено.
  const char *name;   IN: имя удаляемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение удаляемого свойства.

  Подпрограмма 'delete' может изменить переданное значение, но это значение не используется библиотекой при возврате из подпрограммы 'delete'. Если
  Подпрограмма 'delete' возвращает отрицательное значение, подпрограмма удаления списка свойств возвращает значение ошибки, но свойство все равно удаляется.

  callback 'copy' вызывается при копировании списка свойств с этим свойством.  H5P_prp_copy_func_t определяется как:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: имя копируемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение копируемого свойства.
  Подпрограмма 'copy' может изменить копируемое значение, и эти изменения будут сохранены как значение свойства.  Если подпрограмма 'copy' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма копирования списка свойств возвращает значение ошибки.

  callback 'compare' вызывается, когда список свойств с этим свойством сравнивается с другим списком свойств.  H5P_prp_compare_func_t определяется как:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size); где parameter callback:
  const void *value1; IN: значение первого сравниваемого свойства.
  const void *value2; IN: значение второго сравниваемого свойства.
  size_t size;        IN: размер значения свойства. Подпрограмма 'compare' не может изменять сравниваемые значения.  Подпрограмма 'compare' должна возвращать положительное значение, если VALUE1 больше, чем VALUE2, отрицательное значение, если VALUE2 больше, чем VALUE1, и ноль, если VALUE1 и VALUE2 равны.

  callback 'close' вызывается, когда список свойств с этим свойством уничтожается. H5P_prp_close_func_t определяется как:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: название закрываемого object.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение закрываемого property. Подпрограмма 'close' может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма 'close' возвращает управление.

  Если подпрограмма 'close' возвращает отрицательное значение, подпрограмма закрытия списка свойств возвращает значение ошибки, но список свойств по-прежнему закрыт.

  Глобальные переменные
  комментарии, ошибки, предположения callback 'set' может быть полезна для проверки диапазона значения, устанавливаемого для свойства, или может выполнять некоторые преобразования/переводы набора значений.  callback 'get' затем [вероятно] отменит преобразование и т. д. Один callback 'get' или 'set' мог бы обработать
  несколько свойств, выполняя различные действия в зависимости от имени свойства или других свойств в списке свойств.

  Для временных object списка свойств не существует процедуры callback 'create'; предполагается, что для начального значения уже выполнены все необходимые настройки.

  Я хотел бы сказать "the property list is not closed", когда процедура 'close' завершается сбоем, но я не думаю, что это возможно из-за того, что другие свойства в списке успешно закрываются и удаляются из списка свойств.  я
  предположим, что можно было бы просто удалить свойства, которые имеют успешные callback 'close', но меня не устраивают последствия висящего вокруг искаженного, незакрываемого списка свойств... Есть комментарии? -QAK

  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5P.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-585)

  Источник: [H5P.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-445) · [H5Ppublic.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1300) · [Адаптер LMX: document.lm2:51440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51440)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a55eb56463967b6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L43574)

  plist_id является member class списка свойств pclass_id.

  **Форма вызова [`H5Pisa_class`](../../docs/core_catalog/bindings/document.lm2#L43574):**

  ```lm2
  document\hdf5\hdf5\H5Pisa_class(input_plist_id input_pclass_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Pisa_class
   Цель Процедура запроса того, относится ли список свойств к определенному class USAGE
  hid_t H5Pisa_class(plist_id, pclass_id)
  hid_t plist_id;         IN: Список свойств для запроса hid_t pclass_id;        IN: class свойств для запроса RETURNS
  Успех: правда (1) или ложь (0).
  Ошибка: отрицательное описание. Эта процедура запрашивает, является ли список свойств member class списка свойств.

  GLOBAL VARIABLES
  Комментарии, ошибки, предположения
  А как насчет возврата значения, указывающего, что class свойства находится дальше в иерархии class?
  примеры ревизии LOG
  --------------------------------------------------------------------------

  см.: H5Pcreate()

  с: 1.6.0

  </details>

  **Реализация C:** [H5P.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1062)

  Источник: [H5P.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1038) · [H5Ppublic.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1550) · [Адаптер LMX: document.lm2:43567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6b933bb69fb85e3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54860)

  H5Piterate() перебирает свойства object свойства, указанного в `id`, который может быть либо списком свойств, либо class свойств, по очереди выполняя указанную операцию над каждым свойством.

  **Результат:** В случае успеха: return value последнего вызова `iter_func`, если оно было ненулевым; ноль, если все свойства обработаны.
  При сбое отрицательное значение

  **Форма вызова [`H5Piterate`](../../docs/core_catalog/bindings/document.lm2#L54860):**

  ```lm2
  document\hdf5\hdf5\H5Piterate(input_id input_idx input_iter_func input_iter_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для каждого свойства object `iter_func` и дополнительная информация, указанная ниже, передаются в
  Операторная function #H5P_iterate_t.

  Итерация начинается с `idx`-го свойства object; следующий элемент, который будет обработан operator, возвращается в `idx.`. Если `idx` — NULL, iterator начинается с первого свойства; поскольку в этом случае точка остановки не возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение.

  Операция `iter_func` получает список свойств или идентификатор class для перебираемого object, `id`, имя текущего свойства внутри object, `name`, и pointer на данные operator, переданные в H5Piterate(), iter_data.

  --------------------------------------------------------------------------
  NAME
  H5Piterate, цель Процедура для перебора свойств в списке свойств или class.

  USAGE
  int H5Piterate(pclass_id, idx, iter_func, iter_data)
  hid_t id; IN: ID of object свойства для перебора
  int *idx;                   IN/OUT: index свойства, начинающийся с H5P_iterate_t iter_func;    IN: Function, function pointer, которая будет вызываться при каждом повторе каждого свойства.
  void *iter_data;            IN/OUT: pointer на данные итерации от пользователя RETURNS
  Успех: возвращает return value последнего вызова ITER_FUNC, если оно не равно нулю, или ноль, если все свойства обработаны. Ошибка: описание отрицательного значения.

  Эта процедура перебирает свойства object свойства, указанного с помощью ID. С помощью этой function можно перебирать свойства как в списках свойств, так и в class. Для каждого свойства object ITER_DATA и некоторая дополнительная информация, указанная ниже, передаются в function ITER_FUNC.

  Итерация начинается со свойства IDX в object, а следующий элемент, который будет обработан operator, возвращается в IDX. Если IDX — это NULL, то iterator начинается с первого свойства; поскольку нет точки остановки
  в этом случае возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение. Значение IDX основано на 0 (т. е. чтобы начать со свойства "first", значение IDX должно быть 0).

  Прототип H5P_iterate_t:
  typedef herr_t (*H5P_iterate_t)(hid_t id, const char *name, void *iter_data);
  Операция получает список свойств или идентификатор class для object.
  при повторении — ID, имя текущего свойства внутри object — NAME и pointer на данные operator, передаваемые в H5Piterate, — ITER_DATA.

  return value operator:
  Ноль заставляет iterator продолжать работу, возвращая ноль, когда все свойства обработаны.
  Позитивное значение заставляет iterator немедленно возвращать это положительное значение, указывая на успех короткого замыкания. iterator можно перезапустить по index следующего свойства.
  Отрицательное значение заставляет iterator немедленно возвращать это значение, что указывает на ошибку. iterator можно перезапустить по index следующего свойства.

  H5Piterate предполагает, что свойства object, идентифицированного ID, остаются неизменными в течение итерации.  Если членство изменяется во время итерации, поведение function не определено.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  предупреждение: H5Piterate() предполагает, что свойства object, идентифицированного `id`, остаются неизменными в течение итерации.
  Если членство изменяется во время итерации, поведение function не определено.

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1175)

  Источник: [H5P.c:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1121) · [H5Ppublic.h:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1570) · [Адаптер LMX: document.lm2:54845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c2cc27f121e395c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L51397)

  Прототипы function

  **Форма вызова [`H5Pregister1`](../../docs/core_catalog/bindings/document.lm2#L51397):**

  ```lm2
  document\hdf5\hdf5\H5Pregister1(input_cls_id input_name input_size input_def_value input_prp_create input_prp_set input_prp_get input_prp_del input_prp_copy input_prp_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME Цель H5Pregister1 Процедура регистрации нового свойства в class списка свойств.

  USAGE
  herr_t H5Pregister1(class, name, size, default, prp_create, prp_set, prp_get, prp_close)
  hid_t class; IN: class списка свойств для закрытия const char *name; IN: Имя свойства для регистрации size_t size; IN: Размер свойства в byte void *def_value;        IN: pointer на buffer, содержащий значение по умолчанию
  для свойства во вновь созданных списках свойств H5P_prp_create_func_t prp_create;   IN: function pointer на callback создания свойства H5P_prp_set_func_t prp_set; IN: function pointer на callback набора свойств H5P_prp_get_func_t prp_get; IN: function pointer на свойство получить callback H5P_prp_delete_func_t prp_delete; IN: function pointer на callback удаления свойства H5P_prp_copy_func_t prp_copy; IN: function pointer на callback копирования свойства H5P_prp_close_func_t prp_close; IN: function pointer на callback закрытия свойства RETURNS Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание
  Регистрирует новое свойство с помощью class списка свойств.

  Свойство будет существовать во всех object списка свойств этого class после завершения этой процедуры. Имя свойства еще не должно существовать. Необходимо указать значение свойства по умолчанию, и во всех новых списках свойств, созданных с использованием этого свойства, будет установлено значение свойства, указанное по умолчанию.

  Для любой из процедур callback можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств.  Их можно использовать в качестве flag, указывающих наличие или отсутствие определенной части информации.  pointer 'default' для свойства нулевого размера может быть установлен в NULL.  callback свойств 'create' и 'close' вызываются для свойств нулевого размера, но callback 'set' и 'get' никогда не вызываются.

  callback 'create' вызывается, когда появляется новый список свойств с этим
  собственность создается.

  H5P_prp_create_func_t определяется как:
  typedef herr_t (*H5P_prp_create_func_t)(hid_t prop_id, const char *name,
  size_t size, void *initial_value);
  , где parameter callback:
  hid_t prop_id;      IN: ID создаваемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения свойства. void *initial_value; IN/OUT: Первоначальное значение создаваемого свойства.
  (Значение 'default' передается в H5Pregister1)
  Процедура 'create' может изменить устанавливаемое значение, и эти изменения будут сохранены как начальное значение свойства.

  Если подпрограмма 'create' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а процедура создания списка свойств возвращает значение ошибки.

  callback 'set' вызывается перед копированием нового значения в свойство. H5P_prp_set_func_t определяется как:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  где parameter callback:
  hid_t prop_id;      IN: ID изменяемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения свойства. void *new_value;    IN/OUT: Значение, устанавливаемое для свойства. Процедура 'set' может изменить устанавливаемое значение, и эти изменения будут сохранены как значение свойства.

  Если подпрограмма 'set' возвращает
  отрицательное значение, новое значение свойства не копируется в свойство, а процедура установки списка свойств возвращает значение ошибки.

  callback 'get' вызывается перед получением значения из свойства. H5P_prp_get_func_t определяется как:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID запрашиваемого списка свойств.
  const char *name;   IN: имя запрашиваемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение, извлекаемое для свойства. Подпрограмма 'get' может изменить извлекаемое значение, и эти изменения будут возвращены вызывающей function.

  Если подпрограмма 'get' возвращает отрицательное значение, возвращается значение свойства, а подпрограмма получения списка свойств возвращает значение ошибки.

  callback 'delete' вызывается, когда свойство удаляется из списка свойств. H5P_prp_delete_func_t определяется как:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID списка свойств, из которого свойство удалено.
  const char *name;   IN: имя удаляемого свойства.
  size_t size;        IN: Размер значения property.
  void *value;        IN/OUT: Значение удаляемого свойства.

  Подпрограмма 'delete' может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма 'delete' возвращает управление. Если процедура 'delete' возвращает отрицательное значение, процедура удаления списка свойств возвращает значение ошибки, но свойство все равно удаляется.

  callback 'copy' вызывается при копировании списка свойств с этим свойством.  H5P_prp_copy_func_t определяется как:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: имя копируемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение копируемого свойства.
  Подпрограмма 'copy' может изменить копируемое значение, и эти изменения будут сохранены как значение свойства.  Если процедура 'copy' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а процедура копирования списка свойств возвращает значение ошибки.

  callback 'close' вызывается, когда список свойств с этим свойством уничтожается. H5P_prp_close_func_t определяется как:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: название закрываемого object.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение закрываемого property. Подпрограмма 'close' может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма 'close' возвращает управление.

  Если подпрограмма 'close' возвращает отрицательное значение, список свойств закрывается.
  подпрограмма возвращает значение ошибки, но список свойств все еще закрыт.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения callback 'set' может быть полезна для проверки диапазона значения, устанавливаемого для свойства, или может выполнять некоторое преобразование/перевод набора значений.  callback 'get' затем [вероятно] отменит преобразование и т. д. Один callback 'get' или 'set' может обрабатывать несколько свойств, выполняя различные действия на основе свойства.
  имя или другие свойства в списке свойств.

  Я хотел бы сказать "the property list is not closed", когда процедура 'close' завершается сбоем, но я не думаю, что это возможно из-за того, что другие свойства в списке успешно закрываются и удаляются из списка свойств.  Я предполагаю, что можно было бы просто удалить свойства, которые имеют успешные callback 'close', но меня не устраивают последствия висящего вокруг искаженного, незакрываемого списка свойств... Есть комментарии? -QAK

  примеры
  ревизия LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5Pdeprec.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-212)

  Источник: [H5Pdeprec.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdeprec.c&lang=ru#line-72) · [H5Ppublic.h:10259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-10259) · [Адаптер LMX: document.lm2:51372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f521d758ef12f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L51435)

  H5Pregister2() регистрирует новое свойство в class списка свойств. Идентификатор `cls_id` можно получить, вызвав H5Pcreate_class(). Свойство будет существовать во всех object списка свойств `cl_id`, созданных после завершения этой процедуры. Имя свойства еще не должно существовать, иначе эта процедура завершится ошибкой. Необходимо указать значение свойства по умолчанию, и во всех новых списках свойств, созданных с использованием этого свойства, для свойства будет установлено значение по умолчанию. Для любой из процедур callback можно установить значение NULL, если они не нужны.

  **Результат:** \herr_t

  **Форма вызова [`H5Pregister2`](../../docs/core_catalog/bindings/document.lm2#L51435):**

  ```lm2
  document\hdf5\hdf5\H5Pregister2(input_cls_id input_name input_size input_def_value input_create input_set input_get input_prp_del input_copy input_compare input_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств. Их можно использовать в качестве flag, указывающих наличие или отсутствие определенной части информации. pointer по умолчанию для свойства нулевого размера может быть установлен на NULL.
  callback свойств `create` и `close` вызываются для свойств нулевого размера, но callback `set` и `get` никогда не вызываются.

  Подпрограмма `create` вызывается, когда появляется новый список свойств с
  это свойство создается. callback #H5P_prp_create_func_t определяется следующим образом:

  это H5P_prp_cb1_t_snip

  parameter этой callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя изменяемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: Значение по умолчанию для создаваемого свойства,
  который будет передан в H5Pregister2() </td>
  </tr>
  </table>

  . Подпрограмма `create` может изменить устанавливаемое значение, и эти изменения будут сохранены как начальное значение свойства.
  Если подпрограмма `create` возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма создания возвращает значение ошибки.

  Подпрограмма `set` вызывается перед копированием нового значения в свойство. callback #H5P_prp_set_func_t определяется следующим образом:

  это H5P_prp_cb2_t_snip

  parameter этой callback определяются следующим образом:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор изменяемого списка свойств</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя изменяемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void *value}</td>
  <td>IN/OUT: pointer на новый pointer значения для изменяемого свойства</td>
  </tr>
  </table>

  Процедура `set` может изменить pointer значения, которое необходимо установить, и
  эти изменения будут использоваться при установке значения свойства.
  Если подпрограмма `set` возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма `set` возвращает значение ошибки. Процедура `set` не будет вызываться для начального значения; будет вызываться только подпрограмма `create`.

  Примечание. callback `set` может быть полезна для проверки диапазона значения, установленного для свойства, или может выполнять некоторые действия.
  преобразование или перевод набора значений. callback `get` затем отменит преобразование или перевод.
  Один callback `get` или `set` может обрабатывать несколько свойств, выполняя различные действия на основе имени свойства или других свойств в списке свойств.

  Подпрограмма `get` вызывается, когда значение извлекается из значения свойства. callback #H5P_prp_get_func_t определяется следующим образом:

  это H5P_prp_cb2_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор запрашиваемого списка свойств</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя запрашиваемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: Значение возвращаемого свойства</td>
  </tr>
  </table>

  Процедура `get` может изменять значение, возвращаемое из
  запрос, и эти изменения будут возвращены вызывающей процедуре.
  Если подпрограмма `set` возвращает отрицательное значение, подпрограмма запроса возвращает значение ошибки.

  Процедура `prp_del` вызывается при удалении свойства из списка свойств. callback #H5P_prp_delete_func_t определяется следующим образом:

  это H5P_prp_cb2_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>`hid_t` `prop_id`</td>
  <td>IN: Идентификатор списка свойств, которым является свойство.
  удаляется из</td>
  </tr>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя свойства в списке</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: Значение удаляемого свойства</td>
  </tr>
  </table>

  Процедура `prp_del` может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма `prp_del` возвращает значение. Если подпрограмма `prp_del` возвращает отрицательное значение,
  процедура удаления списка свойств возвращает значение ошибки, но свойство все равно удаляется.

  Подпрограмма `copy` вызывается, когда новый список свойств с этим свойством создается с помощью операции `copy`.
  callback #H5P_prp_copy_func_t определяется следующим образом:

  это H5P_prp_cb1_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя копируемого свойства</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN/OUT: Значение копируемого свойства</td>
  </tr>
  </table>

  Процедура `copy` может изменить устанавливаемое значение, и эти изменения будут сохранены как новое значение свойства. Если подпрограмма `copy` возвращает отрицательное значение, новая
  значение свойства не копируется в свойство, и подпрограмма `copy` возвращает значение ошибки.

  Подпрограмма `compare` вызывается, когда список свойств с этим свойством сравнивается с другим списком свойств с тем же свойством. callback #H5P_prp_compare_func_t определяется следующим образом:

  это H5P_prp_compare_func_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const void * value1}</td>
  <td>IN: Значение первого свойства для сравнения</td>
  </tr>
  <tr>
  <td>\TText{const void * value2}</td>
  <td>IN: Значение второго свойства для сравнения Compare</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в byte</td>
  </tr>
  </table>

  Процедура `compare` не может изменять значения. Подпрограмма `compare` должна возвращать положительное значение, если `value1` больше, чем `value2`, и отрицательное значение, если `value2` больше, чем
  value1 и ноль, если `value1` и `value2` равны.

  Подпрограмма `close` вызывается, когда закрывается список свойств с этим свойством. callback #H5P_prp_close_func_t определяется следующим образом:

  это H5P_prp_cb1_t_snip

  parameter callback определяются следующим образом:

  <table>
  <tr>
  <td>\TText{const char * name}</td>
  <td>IN: Имя свойства в списке</td>
  </tr>
  <tr>
  <td>\TText{size_t size}</td>
  <td>IN: Размер свойства в bytes</td>
  </tr>
  <tr>
  <td>\TText{void * value}</td>
  <td>IN: Значение для закрываемого свойства</td>
  </tr>
  </table>

  Процедура `close` может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма `close` возвращает значение.
  Если подпрограмма `close` возвращает отрицательное значение, свойство
  Процедура закрытия списка возвращает значение ошибки, но список свойств по-прежнему закрыт.

  --------------------------------------------------------------------------
  Имя
  H5Pregister2
  Назначение
  Регистрация нового property в class property list. Использование
  herr_t H5Pregister2(class, name, size, default, prp_create, prp_set, prp_get, prp_close)
  hid_t class; IN: class списка свойств для закрытия const char *name; IN: имя свойства для регистрации
  size_t size;            IN: Размер свойства в byte. void *def_value;        IN: pointer на buffer, содержащий значение по умолчанию для свойства во вновь созданных списках свойств.

  H5P_prp_create_func_t prp_create;   IN: function pointer на callback создания свойства H5P_prp_set_func_t prp_set; IN: function pointer на callback набора свойств H5P_prp_get_func_t prp_get; IN: function pointer на callback свойства H5P_prp_delete_func_t prp_delete; IN: function pointer на callback удаления свойства H5P_prp_copy_func_t prp_copy; IN: function pointer на callback копирования свойства H5P_prp_compare_func_t prp_cmp; IN: function pointer на callback сравнения свойств
  H5P_prp_close_func_t prp_close; IN: function pointer на callback закрытия свойства Возвращаемое значение Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Регистрирует новое свойство в class списка свойств.

  Свойство будет существовать во всех object списка свойств этого class после завершения этой процедуры. Имя свойства еще не должно существовать. Необходимо указать значение свойства по умолчанию, и во всех новых списках свойств, созданных с использованием этого свойства, будет установлено значение свойства, указанное по умолчанию.

  Для любой из процедур callback можно установить значение NULL, если они не нужны.

  Свойства нулевого размера разрешены и не сохраняют никаких данных в списке свойств.  Их можно использовать в качестве flag, указывающих наличие или отсутствие определенной части информации.  pointer 'default' для свойства нулевого размера может быть установлен в NULL.  callback свойств 'create' и 'close' вызываются для свойств нулевого размера, но callback 'set' и 'get' никогда не вызываются.

  callback 'create' вызывается, когда создается новый список свойств с этим свойством.

  H5P_prp_create_func_t определяется как:
  typedef herr_t (*H5P_prp_create_func_t)(hid_t prop_id, const char *name,
  size_t size, void *initial_value);
  , где parameter callback:
  hid_t prop_id;      IN: ID создаваемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения property.
  void *initial_value; IN/OUT: Первоначальное значение создаваемого свойства.
  (Значение 'default' передается в H5Pregister2.) Подпрограмма 'create' может изменить устанавливаемое значение, и эти изменения будут сохранены как начальное значение свойства.

  Если подпрограмма 'create' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а процедура создания списка свойств возвращает значение ошибки.

  callback 'set' вызывается перед копированием нового значения в свойство. H5P_prp_set_func_t определяется как:
  typedef herr_t (*H5P_prp_set_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID изменяемого списка свойств.
  const char *name;   IN: имя изменяемого свойства.
  size_t size;        IN: Размер значения свойства. void *new_value;    IN/OUT: Значение, устанавливаемое для свойства. Подпрограмма 'set' может изменить устанавливаемое значение, и эти изменения будут сохранены как значение свойства.

  Если подпрограмма 'set' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а подпрограмма установки списка свойств возвращает значение ошибки.

  callback 'get' вызывается перед получением значения из свойства. H5P_prp_get_func_t определяется как:
  typedef herr_t (*H5P_prp_get_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value);
  где parameter callback:
  hid_t prop_id;      IN: ID запрашиваемого списка свойств.
  const char *name;   IN: имя запрашиваемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение, извлекаемое для свойства. Подпрограмма 'get' может изменить извлекаемое значение, и эти изменения будут возвращены вызывающей function.

  Если подпрограмма 'get' возвращает отрицательное значение, возвращается значение свойства, а подпрограмма получения списка свойств возвращает значение ошибки.

  callback 'delete' вызывается, когда свойство удаляется из списка свойств. H5P_prp_delete_func_t определяется как:
  typedef herr_t (*H5P_prp_delete_func_t)(hid_t prop_id, const char *name,
  size_t size, void *value); где parameter callback:
  hid_t prop_id;      IN: ID списка свойств, из которого свойство удалено.
  const char *name;   IN: имя удаляемого свойства.
  size_t size;        IN: Размер значения свойства void *value;        IN/OUT: Значение удаляемого свойства.

  Подпрограмма 'delete' может изменить переданное значение, но это значение не используется библиотекой при возврате из подпрограммы 'delete'. Если подпрограмма 'delete' возвращает отрицательное значение, удаление списка свойств
  подпрограмма возвращает значение ошибки, но свойство все равно удаляется.

  callback 'copy' вызывается при копировании списка свойств с этим свойством.  H5P_prp_copy_func_t определяется как:
  typedef herr_t (*H5P_prp_copy_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: имя копируемого свойства.
  size_t size;        IN: Размер значения свойства.
  void *value;        IN: значение копируемого свойства.
  Подпрограмма 'copy' может изменить копируемое значение, и эти изменения будут сохранены как значение свойства.  Если процедура 'copy' возвращает отрицательное значение, новое значение свойства не копируется в свойство, а процедура копирования списка свойств возвращает значение ошибки.

  callback 'compare' вызывается, когда список свойств с этим свойством сравнивается с другим списком свойств.  H5P_prp_compare_func_t — это
  определяется как:
  typedef int (*H5P_prp_compare_func_t)( void *value1, void *value2,
  size_t size); где parameter callback:
  const void *value1; IN: значение первого сравниваемого свойства.
  const void *value2; IN: значение второго сравниваемого свойства.
  size_t size;        IN: размер значения свойства. Подпрограмма 'compare' не может изменять сравниваемые значения.
  Подпрограмма 'compare' должна возвращать положительное значение, если VALUE1 больше, чем VALUE2, отрицательное значение, если VALUE2 больше, чем VALUE1, и ноль, если VALUE1 и VALUE2 равны.

  callback 'close' вызывается, когда список свойств с этим свойством уничтожается. H5P_prp_close_func_t определяется как:
  typedef herr_t (*H5P_prp_close_func_t)(const char *name, size_t size,
  void *value); где parameter callback:
  const char *name;   IN: имя закрываемого property.
  size_t size;        IN: Размер значения свойства void *value;        IN: значение закрываемого property. Подпрограмма 'close' может изменить переданное значение, но это значение не используется библиотекой, когда подпрограмма 'close' возвращает управление.

  Если подпрограмма 'close' возвращает отрицательное значение, список свойств закрывается.
  подпрограмма возвращает значение ошибки, но список свойств все еще закрыт.

  Глобальные переменные
  комментарии, ошибки, предположения callback 'set' может быть полезна для проверки диапазона значения, устанавливаемого для свойства, или может выполнять некоторое преобразование/перевод набора значений.  callback 'get' затем [вероятно] отменит преобразование и т. д. Один callback 'get' или 'set' может обрабатывать несколько свойств, выполняя различные действия на основе свойства.
  имя или другие свойства в списке свойств.

  Я хотел бы сказать "the property list is not closed", когда процедура 'close' завершается сбоем, но я не думаю, что это возможно из-за того, что другие свойства в списке успешно закрываются и удаляются из списка свойств.  Я предполагаю, что можно было бы просто удалить свойства, которые имеют успешные callback 'close', но меня не устраивают последствия висящего вокруг искаженного, незакрываемого списка свойств... Есть комментарии? -QAK

  примеры
  Журнал изменений
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5P.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-402)

  Источник: [H5P.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-247) · [H5Ppublic.h:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1616) · [Адаптер LMX: document.lm2:51402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51402)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a855fb73e8b651c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Premove`](../../docs/core_catalog/bindings/document.lm2#L48347)

  H5Premove() удаляет свойство из списка свойств. Как свойства, которые существовали на момент создания списка свойств (т. е. свойства, зарегистрированные с помощью H5Pregister()), так и свойства, добавленные в список после его создания (т. е. добавленные с помощью H5Pinsert1(), могут быть удалены из списка свойств. Свойства не нужно удалять из списка свойств до закрытия самого списка; они будут освобождены автоматически при вызове H5Pclose().

  **Результат:** \herr_t

  **Форма вызова [`H5Premove`](../../docs/core_catalog/bindings/document.lm2#L48347):**

  ```lm2
  document\hdf5\hdf5\H5Premove(input_plist_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если для удаленного свойства существует callback `close`, он будет вызван до освобождения свойства.

  -------------------------------------------------------------------------- NAME H5Premove Цель Процедура удаления свойства из списка свойств. USAGE
  herr_t H5Premove(plist_id, name) hid_t plist_id;         IN: Список свойств для изменения const char *name;       IN: Имя свойства, которое нужно удалить. RETURNS Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание
  Удаляет свойство из списка свойств.

  Как свойства, которые существовали на момент создания списка свойств (т. е. свойства, зарегистрированные с помощью H5Pregister2), так и свойства, добавленные в список после его создания (т. е. добавленные с помощью H5Pinsert2), могут быть удалены из списка свойств. Свойства не обязательно удалять из списка свойств до закрытия самого списка, они будут освобождены автоматически при вызове H5Pclose.
  callback 'close' для этого свойства вызывается до освобождения свойства, если callback существует.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1295)

  Источник: [H5P.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1268) · [H5Ppublic.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1897) · [Адаптер LMX: document.lm2:48335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c638a7bb91872e43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset`](../../docs/core_catalog/bindings/document.lm2#L50031)

  H5Pset() устанавливает новое значение свойства в списке свойств. Если для этого свойства зарегистрирована процедура callback `set`, `value` будет передана в эту процедуру, и любые изменения в `value` будут использоваться при установке значения свойства. Информация, на которую указывает pointer `value` (возможно, измененная callback `set`), копируется в значение списка свойств и может быть изменена приложением, выполняющим вызов H5Pset(), не затрагивая значение свойства.

  **Результат:** \herr_t

  **Форма вызова [`H5Pset`](../../docs/core_catalog/bindings/document.lm2#L50031):**

  ```lm2
  document\hdf5\hdf5\H5Pset(input_plist_id input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя свойства должно существовать, иначе эта процедура завершится ошибкой.

  Если процедура callback `set` возвращает ошибку, значение свойства не будет изменено.

  Эту подпрограмму нельзя вызывать для свойств нулевого размера, и в этом случае она вернет ошибку.

  -------------------------------------------------------------------------- Имя H5Pset Цель Процедура для установки значения свойства в списке свойств. Использование
  herr_t H5Pset(plist_id, name, value) hid_t plist_id;         IN: Список свойств для поиска свойства в
  const char *name;       IN: Имя свойства для установки void *value;            IN: pointer на значение свойства Результат. Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Устанавливает новое значение свойства в списке свойств.

  Имя свойства должно существовать, иначе эта процедура завершится ошибкой. Если для этого свойства зарегистрирована процедура callback 'set', то 'value' будет передан в эту процедуру и
  любые изменения в 'value' будут использоваться при установке значения свойства. Информация, на которую указывает pointer 'value' (возможно, измененная callback 'set'), копируется в значение списка свойств и может быть изменена приложением, выполняющим вызов H5Pset, не затрагивая значение свойства.

  Если процедура callback 'set' возвращает ошибку, значение свойства не будет изменено.  Эту подпрограмму нельзя вызывать для свойств нулевого размера.
  и в этом случае вернет ошибку.

  Глобальные переменные
  Комментарии, ошибки и допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-643)

  Источник: [H5P.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-611) · [H5Ppublic.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1923) · [Адаптер LMX: document.lm2:50018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50018)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f4e2a8a24e54ba9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56955)

  H5Pset_dataset_io_hyperslab_selection() предназначен для использования вместе с #H5S_PLIST для файлового dataspace ID при вызове H5Dread() или H5Dwrite(). При использовании с #H5S_PLIST выбор, созданный одним или несколькими вызовами этой процедуры, используется для определения того, к каким элементам dataset необходимо получить доступ.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_dataset_io_hyperslab_selection`](../../docs/core_catalog/bindings/document.lm2#L56955):**

  ```lm2
  document\hdf5\hdf5\H5Pset_dataset_io_hyperslab_selection(input_plist_id input_rank input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ранг — это размерность выборки, определяющая размер array `start`, `stride`, `count`,  и `block`.
  ранг должен быть между 1 и #H5S_MAX_RANK включительно.

  parameter `op`, `start`, `stride`, `count`,  и `block` ведут себя идентично их поведению для H5Sselect_hyperslab(); подробности об их использовании см. в документации к этой процедуре.

  -------------------------------------------------------------------------
  function: H5Pset_dataset_io_hyperslab_selection

  Назначение: H5Pset_dataset_io_hyperslab_selection() предназначен для использования в сочетании с использованием H5S_PLIST для файлового dataspace ID при вызове H5Dread() или H5Dwrite().  При использовании с H5S_PLIST выбор, созданный одним или несколькими вызовами этой процедуры, используется для определения того, к каким элементам dataset необходимо получить доступ.

  'rank' — размерность выделения, определяющая размер array 'start', 'stride', 'count',  и 'block'.
  'rank' должен находиться между 1 и H5S_MAX_RANK включительно.

  parameter 'op', 'start', 'stride', 'count',  и 'block' ведут себя идентично их поведению для H5Sselect_hyperslab(); подробности об их использовании см. в документации к этой процедуре.

  с: 1.14.0

  </details>

  **Реализация C:** [H5Pdxpl.c:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2259)

  Источник: [H5Pdxpl.c:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdxpl.c&lang=ru#line-2235) · [H5Ppublic.h:8535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-8535) · [Адаптер LMX: document.lm2:56936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1f3c06a85b8768a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52882)

  cache метаданных библиотеки довольно консервативен в отношении хранения метаданных object HDF5 (заголовки object, structure index фрагментов и т. д.), что может привести к увеличению размера cache, что приведет к нехватке memory в приложении или системе. Если свойство "evict on close" включено, оно приведет к удалению всех метаданных object из cache, если на метаданные не ссылается какой-либо другой открытый object.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_evict_on_close`](../../docs/core_catalog/bindings/document.lm2#L52882):**

  ```lm2
  document\hdf5\hdf5\H5Pset_evict_on_close(input_fapl_id input_evict_on_close)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function применяется только к спискам свойств доступа к файлам.

  Поведение библиотеки по умолчанию — не выселять при закрытии object или файла.

  При применении к списку свойств доступа к файлу любой впоследствии открытый object унаследует свойство "evict on close", и его метаданные будут удалены при закрытии object.

  -------------------------------------------------------------------------
  function: H5Pset_evict_on_close

  Цель: устанавливает значение свойства evict_on_close.

  Если это свойство установлено, закрытие object HDF5 приведет к очистке и исключению записей cache метаданных object из cache.

  В настоящее время реализовано только для dataset.

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:4929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4929)

  Источник: [H5Pfapl.c:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4913) · [H5Ppublic.h:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4542) · [Адаптер LMX: document.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_54e2d287a91b835f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L56632)

  H5Pset_gc_references() устанавливает flag ссылок на сбор мусора для файла.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_gc_references`](../../docs/core_catalog/bindings/document.lm2#L56632):**

  ```lm2
  document\hdf5\hdf5\H5Pset_gc_references(input_fapl_id input_gc_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки на регион dataset и другие type ссылок используют пространство в глобальной heap файла HDF5. Если включен сбор мусора и пользователь передает неинициализированное значение в ссылочную structure, heap может быть повреждена. Однако если сбор мусора отключен и пользователь повторно использует ссылку, предыдущий блок heap станет потерянным и не будет возвращен в свободное пространство heap.

  Когда сбор мусора включен, пользователь должен инициализировать ссылочные structure 0, иначе есть риск повреждения heap.

  Значение по умолчанию для ссылок на сбор мусора отключено.

  -------------------------------------------------------------------------
  function: H5Pset_gc_references

  Назначение: Устанавливает flag ссылок на сбор мусора для файла.
  Ссылки на регионы dataset (и, возможно, другие type ссылок) используют пространство в heap файла.  Если включен сбор мусора и пользователь передает неинициализированное значение в ссылочную structure, heap может быть повреждена.  Однако если сбор мусора отключен и пользователь повторно использует ссылку, предыдущий блок heap станет потерянным и не будет возвращен в свободное пространство heap.  Когда сбор мусора включен, пользователь должен инициализировать ссылочные structure 0, иначе он рискует повредить heap.

  Значение по умолчанию для ссылок на сбор мусора отключено, на всякий случай.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Pfapl.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2421)

  Источник: [H5Pfapl.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2399) · [H5Ppublic.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-4907) · [Адаптер LMX: document.lm2:56622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56622)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c1a5c86437aa535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L56391)

  H5Pset_map_iterate_hints() настраивает поведение H5Miterate() при предварительной выборке ключей для итерации. parameter `key_prefetch_size` указывает количество ключей для предварительной выборки за раз во время итерации. parameter `key_alloc_size` указывает начальный размер buffer, выделенного для хранения этих предварительно выбранных ключей. Если этот buffer слишком мал, он будет перераспределен в больший размер, хотя это может привести к дополнительному вводу-выводу.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_map_iterate_hints`](../../docs/core_catalog/bindings/document.lm2#L56391):**

  ```lm2
  document\hdf5\hdf5\H5Pset_map_iterate_hints(input_mapl_id input_key_prefetch_size input_key_alloc_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_map_iterate_hints

  Цель: H5Pset_map_iterate_hints настраивает поведение H5Miterate при предварительной выборке ключей для итерации. parameter KEY_PREFETCH_SIZE указывает количество ключей для предварительной выборки за раз во время итерации. parameter KEY_ALLOC_SIZE указывает начальный размер buffer, выделенного для хранения этих предварительно выбранных ключей. Если этот buffer слишком мал, он будет перераспределен в больший размер, хотя это может привести к дополнительному вводу-выводу.

  Перейти на DAOS VOL code? DSINC

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pmapl.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=ru#line-151)

  Источник: [H5Pmapl.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pmapl.c&lang=ru#line-133) · [H5Ppublic.h:9236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-9236) · [Адаптер LMX: document.lm2:56377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d7e9ec61045a2dda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53153)

  field structure #H5AC_cache_config_t показаны ниже: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53153):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Pset_mdc_config() пытается установить исходную конфигурацию cache метаданных на указанное значение.  Если будет обнаружена неверная конфигурация, произойдет сбой.  Эта конфигурация используется при открытии файла.

  Подробную информацию о том, что настраивается, см. в обзоре cache метаданных в разделе «Специальные темы» руководства пользователя. Если вы не прочитали и не поняли эту документацию, вам действительно не следует использовать вызов API.

  -------------------------------------------------------------------------
  function: H5Pset_mdc_config

  Цель: установить начальную конфигурацию изменения размера cache метаданных в целевом FAPL.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pfapl.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2326)

  Источник: [H5Pfapl.c:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2315) · [H5Ppublic.h:5148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5148) · [Адаптер LMX: document.lm2:53131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e4de44b047b2c53c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53178)

  H5Pset_mdc_image_config() устанавливает параметр изображения cache метаданных со значениями конфигурации, указанными `config_ptr`, для списка свойств доступа к файлам, указанного в `plist_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_image_config`](../../docs/core_catalog/bindings/document.lm2#L53178):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_image_config(input_plist_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #H5AC_cache_image_config_t определяется следующим образом:
  H5ACpublic.h H5AC_cache_image_config_t_snip \click4more

  Ограничения: Хотя запрос образа cache при открытии файла read-only является очевидной ошибкой, в целом невозможно проверить эту ошибку при вызове H5Pset_mdc_image_config(). В этом случае вместо того, чтобы потерпеть неудачу при последующем открытии файла, библиотека молча игнорирует запрос изображения файла.\n Также ошибкой является запрос образа cache для файла, который не поддерживает сообщения о расширении суперблока (т. е. версия суперблока ниже 2). Как указано выше, не всегда возможно обнаружить эту ошибку в вызове H5Pset_mdc_image_config(), и поэтому запрос образа cache в этом случае также завершится с ошибкой.\n Параллельное создание образов cache в настоящее время отключено - как и выше, любой запрос образа cache в этом context завершится автоматически.\n Файлы с изображениями cache могут быть прочитаны в параллельных приложениях, но учтите, что загрузка образа cache — это коллективная операция, запускаемая первой операцией, которая обращается к метаданным после открытия файла. (или, если включены постоянные менеджеры свободного пространства, при первом выделении или освобождении файлового пространства или чтении статуса менеджера файлового пространства, в зависимости от того, что наступит раньше). Таким образом, параллельный процесс может зайти в тупик, если какой-либо процесс не участвует в этом доступе.\n В длительных последовательностях закрытия и открытия файла редко используемые метаданные могут накапливаться в образе cache до такой степени, что стоимость хранения и восстановления этих метаданных превышает выгоду от сохранения часто используемых метаданных в образе cache. При реализации
  #H5AC_cache_image_config_t::entry_ageout  должен решить эту проблему. Тем временем, отказ от запроса образа cache каждые n циклов закрытия/открытия файла может быть приемлемым решением. Выбор `n` будет зависеть от поведения приложения, но \TText{n = 10} кажется хорошей отправной точкой.

  -------------------------------------------------------------------------
  function: H5Pset_mdc_image_config

  Цель: установить начальную конфигурацию образа cache метаданных в целевом FAPL.

  с: 1.10.1

  </details>

  **Реализация C:** [H5Pfapl.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2242)

  Источник: [H5Pfapl.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-2231) · [H5Ppublic.h:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5694) · [Адаптер LMX: document.lm2:53158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ec7d8faea5c1417).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L53042)

  cache метаданных — это центральная часть библиотеки HDF5, с помощью которой происходит чтение и запись всех метаданных файла. Метаданные файла обычно невидимы для пользователя и используются библиотекой для таких целей, как поиск и индексирование данных. Метаданные файла не следует путать с метаданными пользователя, которые состоят из атрибутов, созданных пользователями и прикрепленных к object HDF5, таким как dataset, с помощью вызовов H5A API .

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mdc_log_options`](../../docs/core_catalog/bindings/document.lm2#L53042):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mdc_log_options(input_plist_id input_is_enabled input_location input_start_on_access)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за сложности cache была создана function трассировки/регистрации, которую разработчики HDF5 могут использовать для отладки и анализа производительности. function, управляющие этой функциональностью, обычно будут полезны очень ограниченному числу разработчиков за пределами группы HDF. function были задокументированы, чтобы помочь пользователям создавать журналы, которые можно отправлять с отчетами об ошибках.

  Управление функциональностью журнала является простым. Ведение журнала включается с помощью function H5Pset_mdc_log_options(), которая изменяет список свойств доступа к файлу, используемый для открытия или создания файла. Эта function имеет flag, определяющий, начинается ли ведение журнала при открытии файла или начинается в состоянии паузы. Сообщения журнала затем можно контролировать с помощью function H5Fstart_mdc_logging() и H5Fstop_mdc_logging().

  H5Pget_mdc_log_options() можно использовать для проверки списка свойств доступа к файлу, а H5Fget_mdc_logging_status() вернет текущее состояние flag журналирования.

  format журнала описан в [Журналирование cache метаданных] (https://\DOCURL/advanced_topics/FineTuningMetadataCache.md).

  -------------------------------------------------------------------------
  function: H5Pset_mdc_log_options

  Цель: настроить параметры журнала cache метаданных.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Pfapl.c:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4626)

  Источник: [H5Pfapl.c:4616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-4616) · [H5Ppublic.h:5178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5178) · [Адаптер LMX: document.lm2:53025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c40b6c7b08087df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L48049)

  H5Pset_mpi_params() устанавливает коммуникатор MPI и информацию, хранящуюся в списке свойств доступа к файлу `fapl_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_mpi_params`](../../docs/core_catalog/bindings/document.lm2#L48049):**

  ```lm2
  document\hdf5\hdf5\H5Pset_mpi_params(input_fapl_id input_comm input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_mpi_params

  Цель: Установить коммуникатор MPI и инфо

  с: 1.12.0

  </details>

  **Реализация C:** [H5Pfapl.c:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5325)

  Источник: [H5Pfapl.c:5315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pfapl.c&lang=ru#line-5315) · [H5Ppublic.h:5675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-5675) · [Адаптер LMX: document.lm2:48025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f25e5294fc33ae8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L43662)

  Подпрограмма 1.8.8 Fortran, представленная в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_nbit`](../../docs/core_catalog/bindings/document.lm2#L43662):**

  ```lm2
  document\hdf5\hdf5\H5Pset_nbit(input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Pset_nbit

  Цель: устанавливает фильтр nbit для списка свойств создания dataset.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pdcpl.c:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2982)

  Источник: [H5Pdcpl.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pdcpl.c&lang=ru#line-2972) · [H5Ppublic.h:6810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-6810) · [Адаптер LMX: document.lm2:43620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_670a4e9e9dbdf158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L53020)

  H5Pset_obj_track_times() устанавливает свойство в списке свойств создания object `plist_id`, которое управляет записью времени, связанного с object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Pset_obj_track_times`](../../docs/core_catalog/bindings/document.lm2#L53020):**

  ```lm2
  document\hdf5\hdf5\H5Pset_obj_track_times(input_plist_id input_track_times)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если для `track_times` установлено значение 1, будут записываться данные времени. Если для track_times установлено значение 0, данные времени не будут записываться.

  Данные о времени можно получить с помощью H5Oget_info(), который вернет их в структуре #H5O_info_t.

  Если время не отслеживается, при запросе оно будет сообщено следующим образом:
  { 12:00 AM UDT, январь. 1, 1970}

  Эта дата и время обычно используются для обозначения начала эпохи UNIX.

  -------------------------------------------------------------------------
  function: H5Pset_obj_track_times

  Цель: установить, будет ли храниться время рождения, доступа, модификации и изменения object.

  Время рождения — это время создания object.  Время доступа — это последний раз, когда метаданные или необработанные данные были прочитаны из этого object.  Время модификации — это последний раз, когда данные для этого object были изменены (либо запись необработанных данных в dataset, либо вставка/изменение/удаление ссылки в группе).  Время изменения — это время последней записи метаданных для этого object (добавление/изменение/удаление атрибута object, увеличение размера dataset и т. д.).

  Если это время не отслеживается, о нем будет сообщено как 12:00 AM UDT, Jan. 1, 1970 (i.e. 0 секунд после эпохи UNIX) при запросе.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Pocpl.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-378)

  Источник: [H5Pocpl.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Pocpl.c&lang=ru#line-354) · [H5Ppublic.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-2805) · [Адаптер LMX: document.lm2:53009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b98e2440f807418d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L48316)

  H5Punregister() удаляет свойство из class списка свойств. Будущие списки свойств, созданные на основе этого class, не будут содержать это свойство; существующие списки свойств, содержащие это свойство, не затрагиваются.

  **Результат:** \herr_t

  **Форма вызова [`H5Punregister`](../../docs/core_catalog/bindings/document.lm2#L48316):**

  ```lm2
  document\hdf5\hdf5\H5Punregister(input_pclass_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME H5Punregister Цель Процедура удаления свойства из class списка свойств. USAGE
  herr_t H5Punregister(pclass_id, name) hid_t pclass_id;         IN: class списка свойств для изменения const char *name;       IN: Имя свойства, которое нужно удалить. RETURNS Возвращает неотрицательное значение в случае успеха и отрицательное значение в случае неудачи.
  описание Удаляет свойство из class списка свойств.

  Списки будущей недвижимости
  созданный из этого class, не будет содержать это свойство. Из существующих списков свойств, в которых для этого свойства все еще используется значение по умолчанию, это свойство будет удалено. Существующие списки свойств, в которых это свойство было изменено, не будут затронуты.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.4.0

  </details>

  **Реализация C:** [H5P.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1414)

  Источник: [H5P.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5P.c&lang=ru#line-1390) · [H5Ppublic.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ppublic.h&lang=ru#line-1955) · [Адаптер LMX: document.lm2:48306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_211a53ecf2b6fa72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
