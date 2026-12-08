# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39436) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-groups-links"></a>
## Группы, ссылки и объекты

Группы образуют иерархию имён. Link связывает имя с объектом или внешней целью; object-методы получают сведения об общей цели, независимо от конкретного пути к ней.

### Создание и обход групп

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `gapl_id`, `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `ginfo`, `idx`, `idx_type`, `order`, `n`, `buf`, `size`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085)

  ------------------------------------------------------------------------- group_id нельзя использовать снова, пока для него не будет вызван другой H5Gcreate() или H5Gopen().

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085):**

  ```lm2
  document\hdf5\hdf5\H5Gclose(input_group_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-866)

  Источник: [H5G.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L855) · [H5Gpublic.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d2f9e5524f967dee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904)

  ------------------------------------------------------------------------- function: H5Gclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904):**

  ```lm2
  document\hdf5\hdf5\H5Gclose_async(input_app_file input_app_func input_app_line input_group_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-896)

  Источник: [H5G.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L886) · [H5Gpublic.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b1f9db2faaf8c19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557)

  --------------------------------------------------------- H5Gcreate1() создает новую группу с указанным именем в указанном месте. `loc_id.` `loc_id`  может быть файлом, группой, dataset, именованным datatype или атрибутом. Если для `loc_id` указан атрибут, dataset или именованный datatype, то группа будет создана в том месте, где прикреплен атрибут, dataset или именованный datatype. Имя name не должно быть уже занято каким-либо другим object, и все родительские группы уже должны существовать.

  **Результат:** \hid_t{группа}

  Успех: object ID новой пустой группы открыт для записи.  Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate1(input_loc_id input_name input_size_hint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-153)

  Источник: [H5Gdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L130) · [H5Gpublic.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_23ceeab0dbfb0cbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581)

  ------------------------------------------------------------------------- H5Gcreate2() создает новую группу в файле. После создания группы можно добавлять ссылки на dataset и на другие группы.

  **Результат:** \hid_t{группа}

  Успех: object ID новой пустой группы открыт для записи.  Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate2(input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-222)

  Источник: [H5G.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L198) · [H5Gpublic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a202d5f52b92edb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223)

  --------------------------------------------------------- H5Gcreate1() не предусматривает использование списков пользовательских свойств; H5Gcreate1() всегда использует свойства по умолчанию. H5Gcreate_anon() не предоставляет имя новой группы и не связывает ее с файловой structure HDF5; эти действия должны выполняться отдельно посредством вызова H5Olink(), который обеспечивает больший контроль над связыванием. H5Gcreate_anon() не предоставляет напрямую механизм подсказки для размера heap группы. Сопоставимую информацию можно включить в список свойств создания группы `gcpl_id` с помощью вызова H5Pset_local_heap_size_hint().

  **Результат:** Успех: object ID новой пустой группы открыт для записи. Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_anon(input_loc_id input_gcpl_id input_gapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-314)

  Источник: [H5G.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L281) · [H5Gpublic.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8deb8692e0644a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633)

  ------------------------------------------------------------------------- function: H5Gcreate_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-247)

  Источник: [H5G.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L236) · [H5Gpublic.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5522145850a8a69b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093)

  ------------------------------------------------------------------------- function: H5Gflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093):**

  ```lm2
  document\hdf5\hdf5\H5Gflush(input_group_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-956)

  Источник: [H5G.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L946) · [H5Gpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_338be3e10d833781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735)

  ------------------------------------------------------------------------- bufsize. В противном случае возвращает отрицательное значение.

  **Результат:** Возвращает количество символов в комментарии, считая знак завершения `NULL`, в случае успеха; возвращаемое значение может быть больше, чем

  **Форма вызова [`H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735):**

  ```lm2
  document\hdf5\hdf5\H5Gget_comment(input_loc_id input_name input_bufsize input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-764)

  Источник: [H5Gpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L933) · [H5Gpublic.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8dee9ba7f8749c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073)

  ------------------------------------------------------------------------- function: H5Gget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания группы.  Список свойств ID следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073):**

  ```lm2
  document\hdf5\hdf5\H5Gget_create_plist(input_group_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-502)

  Источник: [H5G.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L488) · [H5Gpublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a7a2d0c585b3230).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028)

  ------------------------------------------------------------------------- H5Gget_info() извлекает информацию о группе в местоположении, указанном `loc_id.`. Информация возвращается в `ginfo.`.

  **Результат:** \hid_t{группа}

  **Форма вызова [`H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info(input_loc_id input_ginfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-584)

  Источник: [H5Gpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L249) · [H5Gpublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ea2a01d51de53f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219)

  **Форма вызова [`H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_async(input_app_file input_app_func input_app_line input_loc_id input_ginfo input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-608)

  Источник: [H5Gpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L284) · [H5Gpublic.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_01e6fdfaf42ef8d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934)

  --------------------------------------------------------- Размер имени object в случае успеха или 0, если имя не связано с идентификатором группы, или отрицательное значение, если произошел сбой

  **Результат:** Возврат

  **Форма вызова [`H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-797)

  Источник: [H5Gpublic.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L339) · [H5Gpublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8caf8fb6364d513f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960)

  **Форма вызова [`H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-823)

  Источник: [H5Gpublic.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L394) · [H5Gpublic.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d0a946e3b76f25e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098)

  --------------------------------------------------------- H5Gget_info_by_name() извлекает информацию о группе `name` в месте, указанном `loc_id.`. Информация возвращается в структуре `ginfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name(input_loc_id input_name input_ginfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-690)

  Источник: [H5Gpublic.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L290) · [H5Gpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a6f8ac064e12f01f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661)

  **Форма вызова [`H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_ginfo input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-714)

  Источник: [H5Gpublic.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L331) · [H5Gpublic.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22a0137a7fe8cf11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753)

  ------------------------------------------------------------------------- H5Gget_linkval() возвращает символы имени object, на который указывает имя символической ссылки, до максимального размера.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753):**

  ```lm2
  document\hdf5\hdf5\H5Gget_linkval(input_loc_id input_name input_size input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-645)

  Источник: [H5Gpublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L851) · [H5Gpublic.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ba06defebc688141).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986)

  ------------------------------------------------------------------------- H5Gget_num_objs() возвращает количество object в группе. Группа указывается по ее идентификатору `loc_id.`. Если передается идентификатор файла, то возвращается количество object в корневой группе.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986):**

  ```lm2
  document\hdf5\hdf5\H5Gget_num_objs(input_loc_id input_num_objs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-901)

  Источник: [H5Gpublic.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1044) · [H5Gpublic.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f147a8cc077a493b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044)

  --------------------------------------------------------- H5Gget_objinfo() возвращает информацию об указанном object через argument `statbuf`.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
           H5Gget_objinfo (loc_id name  ...)
           H5Gget_objinfo (obj_id .     ...)
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objinfo(input_loc_id input_name input_follow_link input_statbuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-951)

  Источник: [H5Gpublic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1067) · [H5Gpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_62d60893cf89d534).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975)

  ------------------------------------------------------------------------- H5Gget_objname_by_idx() возвращает имя object, указанного index `idx` в группе `loc_id.`

  **Результат:** Возвращает размер имени object в случае успеха или 0, если с идентификатором группы не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objname_by_idx(input_loc_id input_idx input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-1189)

  Источник: [H5Gpublic.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1126) · [H5Gpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_254da4d712dd8857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743)

  ------------------------------------------------------------------------ H5Gget_objtype_by_idx() возвращает type object, указанного index `idx` в группе `loc_id.`

  **Результат:** Возвращает type object в случае успеха. В противном случае возвращает отрицательное значение.

  Успех: H5G_GROUP(1), H5G_DATASET(2), H5G_TYPE(3)
  Ошибка: H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objtype_by_idx(input_loc_id input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-1251)

  Источник: [H5Gdeprec.c:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L1238) · [H5Gpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d64dfa0509057260).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481)

  --------------------------------------------------------- H5Giterate() перебирает элементы имени в файле или группе, указанной с помощью `loc_id.`. Для каждого object в группе операторной function передается \p op_data и некоторая дополнительная информация, указанная ниже. Итерация начинается с object `idx` в группе, а следующий элемент, который будет обработан operator, возвращается в `idx.`. Если `idx` — это NULL, то iterator начинается с первого member группы; поскольку в этом случае точка остановки не возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение. H5Giterate() не следует рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \herr_t

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481):**

  ```lm2
  document\hdf5\hdf5\H5Giterate(input_loc_id input_name input_idx input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-839)

  Источник: [H5Gdeprec.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L814) · [H5Gpublic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0666dddd4499cee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244)

  ------------------------------------------------------------------------- H5Glink() создает новое имя для object, который имеет какое-то текущее имя, возможно, одно из многих имен, которые он имеет в данный момент.

  **Результат:** \herr_t

  **Форма вызова [`H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244):**

  ```lm2
  document\hdf5\hdf5\H5Glink(input_cur_loc_id input_type input_cur_name input_new_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-296)

  Источник: [H5Gdeprec.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L287) · [H5Gpublic.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3314fbbfce62dfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575)

  ------------------------------------------------------------------------- H5Glink2() создает новое имя для object, который имеет какое-то текущее имя, возможно, одно из многих имен, которые он имеет в данный момент.

  **Результат:** \herr_t

  **Форма вызова [`H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575):**

  ```lm2
  document\hdf5\hdf5\H5Glink2(input_cur_loc_id input_cur_name input_type input_new_loc_id input_new_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-383)

  Источник: [H5Gdeprec.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L374) · [H5Gpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c58649aa1468300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383)

  ------------------------------------------------------------------------- H5Gmove() переименовывает object в файле HDF5. Исходное имя src_name не связано с графом группы, а новое имя \p dst_name вставляется как atomic операция. Оба имени интерпретируются относительно `loc_id`, который является идентификатором файла или группы.

  **Результат:** \herr_t

  **Форма вызова [`H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383):**

  ```lm2
  document\hdf5\hdf5\H5Gmove(input_src_loc_id input_src_name input_dst_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-477)

  Источник: [H5Gdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L469) · [H5Gpublic.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ff7677a556ddc9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426)

  --------------------------------------------------------- H5Gmove2() переименовывает object в файле HDF5. Исходное имя src_name не связано с графом группы, а новое имя \p dst_name вставляется как atomic операция.

  **Результат:** \herr_t

  **Форма вызова [`H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426):**

  ```lm2
  document\hdf5\hdf5\H5Gmove2(input_src_loc_id input_src_name input_dst_loc_id input_dst_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-521)

  Источник: [H5Gdeprec.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L513) · [H5Gpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f0b156dbfbeba172).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346)

  --------------------------------------------------------- H5Gopen1() открывает существующую группу `name` в месте, указанном `loc_id.`.

  **Результат:** \hid_t{группа}

  Успех: object ID группы.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346):**

  ```lm2
  document\hdf5\hdf5\H5Gopen1(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-248)

  Источник: [H5Gdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L233) · [H5Gpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12eb516bfe67fca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268)

  ------------------------------------------------------------------------- H5Gopen2() открывает существующую группу `name` в месте, указанном `loc_id.`.

  **Результат:** \hid_t{группа}

  Успех: object ID группы.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268):**

  ```lm2
  document\hdf5\hdf5\H5Gopen2(input_loc_id input_name input_gapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-430)

  Источник: [H5G.c:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L414) · [H5Gpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_65899c92f536216c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464)

  ------------------------------------------------------------------------- function: H5Gopen_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464):**

  ```lm2
  document\hdf5\hdf5\H5Gopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_gapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-455)

  Источник: [H5G.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L444) · [H5Gpublic.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e5cd1fe9f7a9d38c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101)

  ------------------------------------------------------------------------- function: H5Grefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101):**

  ```lm2
  document\hdf5\hdf5\H5Grefresh(input_group_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5G.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-994)

  Источник: [H5G.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L984) · [H5Gpublic.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc71a9a6dad0490d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330)

  ------------------------------------------------------------------------- H5Gset_comment() устанавливает комментарий для object, указанного \p loc_id, и имя для комментария. Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330):**

  ```lm2
  document\hdf5\hdf5\H5Gset_comment(input_loc_id input_name input_comment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-701)

  Источник: [H5Gdeprec.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L686) · [H5Gpublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcec398c1fe8999e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405)

  ------------------------------------------------------------------------- H5Gunlink() удаляет object, указанный `name`, из группового графа и уменьшает счетчик ссылок для object, на который указывает `name`. Это действие устраняет любую связь между именем и object, на который указывает имя.

  **Результат:** \herr_t

  **Форма вызова [`H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405):**

  ```lm2
  document\hdf5\hdf5\H5Gunlink(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Gdeprec.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-598)

  Источник: [H5Gdeprec.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L590) · [H5Gpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4d48a7b6d8d5a70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814)

  ------------------------------------------------------------------------- function: H5garbage_collect

  **Результат:** Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814):**

  ```lm2
  document\hdf5\hdf5\H5garbage_collect()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-561)

  Источник: [H5.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L543) · [H5public.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e9b650a1847a6a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093)

  H5get_free_list_sizes() получает текущий размер различных типов свободных списков, которые библиотека использует для управления memory. Размеры свободных списков можно установить с помощью H5set_free_list_limits(), а сбор мусора — с помощью H5garbage_collect(). Эти списки являются глобальными для всей библиотеки.

  **Результат:** \herr_t

  **Форма вызова [`H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093):**

  ```lm2
  document\hdf5\hdf5\H5get_free_list_sizes(input_reg_size input_arr_size input_blk_size input_fac_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-639)

  Источник: [H5public.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L681) · [H5public.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dd07cd05d21507bc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134)

  H5get_libversion() извлекает основной, дополнительный номера и номера версий версии библиотеки HDF5, связанной с приложением.

  **Результат:** \herr_t

  **Форма вызова [`H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134):**

  ```lm2
  document\hdf5\hdf5\H5get_libversion(input_majnum input_minnum input_relnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-799)

  Источник: [H5public.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L700) · [H5public.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L716)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_74a0dee6520a9bcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921)

  ------------------------------------------------------------------------ H5LDget_dset_dims() извлекает текущие размеры измерений для dataset `did` через parameter `cur_dims.`. Он вернет ошибку, если `cur_dims` равен NULL.

  **Результат:** \herr_t

  Успех: 0
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_dims(input_did input_cur_dims)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LD.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-572)

  Источник: [H5LD.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L561) · [H5LDpublic.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1b3455e97ff3e1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739)

  --------------------------------------------------------- H5LDget_dset_dims() извлекает выбранные данные из dataset и сохраняет данные в parameter `buf.`. Разница между parameter `prev_dims` и cur_dims указывает размеры измерений данных, которые необходимо выбрать из dataset. Обратите внимание, что `cur_dims` должно иметь хотя бы одно измерение, размер которого больше соответствующего измерения в `prev_dims.`. Пользователи могут определить размер buf, умножив размер datatype dataset на количество выбранных элементов.

  **Результат:** \herr_t

  Успех: 0
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_elmts(input_did input_prev_dims input_cur_dims input_fields input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LD.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-604)

  Источник: [H5LD.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L593) · [H5LDpublic.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff10f95b601b2042).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227)

  --------------------------------------------------------- H5LDget_dset_type_size() позволяет пользователю узнать размер datatype для dataset, связанного с `did.`. Если parameter `fields` равен NULL, эта процедура просто возвращает размер datatype dataset. Если dataset имеет составной datatype, а `fields` не является NULL, эта процедура возвращает размер типа(ов) данных для выбранных field, указанных в `fields.`. Обратите внимание, что «,» — это разделитель для field составного datatype, а «.» (точка) — разделитель для вложенных field. Используйте обратную косую черту (\), чтобы экранировать символы в именах field, которые конфликтуют с этими двумя разделителями.

  **Результат:** В случае успеха возвращает размер в byte datatype dataset. В противном случае возвращается 0.

  Успех: размер в byte datatype dataset.
  Ошибка: 0 (допустимые datatype никогда не имеют нулевого размера)

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_type_size(input_did input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LD.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-588)

  Источник: [H5LD.c:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L577) · [H5LDpublic.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ba184745102a31f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521)

  H5Lcopy() копирует ссылку, указанную `src_name`, из местоположения, указанного `src_loc_id`, в местоположение, указанное dst_loc_id. Новая копия ссылки создается с именем dst_name.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521):**

  ```lm2
  document\hdf5\hdf5\H5Lcopy(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-193)

  Источник: [H5L.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L181) · [H5Lpublic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05a2c139ab695a5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684)

  H5Lcreate_external() создает новую внешнюю ссылку. Внешняя ссылка — это мягкая ссылка на object в файле HDF5, отличном от местоположения ссылки, т. е. на внешний object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_external(input_file_name input_obj_name input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-609)

  Источник: [H5L.c:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L591) · [H5Lpublic.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ac6afb9bbdba60c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473)

  H5Lcreate_hard() создает новую жесткую ссылку на уже существующий object в файле HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard(input_cur_loc input_cur_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-527)

  Источник: [H5L.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L513) · [H5Lpublic.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c20cd0e80899eac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375)

  ------------------------------------------------------------------------- function: H5Lcreate_hard_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard_async(input_app_file input_app_func input_app_line input_cur_loc_id input_cur_name input_new_loc_id input_new_name input_lcpl_id input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-558)

  Источник: [H5L.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L543) · [H5Lpublic.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9922a81279980a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564)

  H5Lcreate_soft() создает новую мягкую ссылку на object в файле HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft(input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-361)

  Источник: [H5L.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L345) · [H5Lpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88011dab14873498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743)

  ------------------------------------------------------------------------- function: H5Lcreate_soft_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft_async(input_app_file input_app_func input_app_line input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-386)

  Источник: [H5L.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L376) · [H5Lpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07306dd8e533ae74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601)

  H5Lcreate_ud() создает ссылку пользовательского type `link_type` с именем `link_name` в месте, указанном в `link_loc_id`, с указанными пользователем данными `udata.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_ud(input_link_loc_id input_link_name input_link_type input_udata input_udata_size input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-712)

  Источник: [H5L.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L690) · [H5Lpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a0885579b89c095).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303)

  H5Ldelete() удаляет ссылку, указанную `name`, из местоположения loc_id.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete(input_loc_id input_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-821)

  Источник: [H5L.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L806) · [H5Lpublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69ae61df8f3941d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492)

  ------------------------------------------------------------------------- function: H5Ldelete_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-845)

  Источник: [H5L.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L835) · [H5Lpublic.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99a79fc249956b7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835)

  H5Ldelete_by_idx() удаляет \Emph{n}-ю ссылку в группе в соответствии с указанным порядком `order` в указанном index index.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-940)

  Источник: [H5L.c:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L923) · [H5Lpublic.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_253bec5f064a7e8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892)

  ------------------------------------------------------------------------- function: H5Ldelete_by_idx_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-965)

  Источник: [H5L.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L955) · [H5Lpublic.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7e1bcd82fcdcad57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321)

  H5Lexists() позволяет приложению определить, существует ли имя ссылки \p в месте, указанном `loc_id.`. Ссылка может быть любого type; проверяется только наличие ссылки с таким именем.

  **Результат:** \herr_t

  Успех: правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321):**

  ```lm2
  document\hdf5\hdf5\H5Lexists(input_loc_id input_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1173)

  Источник: [H5L.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1163) · [H5Lpublic.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c2b9b326d383d50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717)

  ------------------------------------------------------------------------- function: H5Lexists_async

  **Результат:** Успех: правда/ложь/FAIL

  --------------------------------------------------------------------------

  **Форма вызова [`H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717):**

  ```lm2
  document\hdf5\hdf5\H5Lexists_async(input_app_file input_app_func input_app_line input_loc_id input_name input_exists input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1201)

  Источник: [H5L.c:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1192) · [H5Lpublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce345af8508bb865).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117)

  H5Lget_info1() возвращает информацию об указанной ссылке через argument `linfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info1(input_loc_id input_name input_linfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-304)

  Источник: [H5Lpublic.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1476) · [H5Lpublic.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64fc051e3205664f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136)

  H5Lget_info2() возвращает информацию об указанной ссылке через argument `linfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info2(input_loc_id input_name input_linfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1242)

  Источник: [H5Lpublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L671) · [H5Lpublic.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3e2bb04fe89a573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959)

  H5Lget_info_by_idx1() возвращает метаданные для ссылки в группе согласно указанному field или index и указанному порядку.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-388)

  Источник: [H5Lpublic.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1554) · [H5Lpublic.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2e123d6e081e81cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985)

  H5Lget_info_by_idx2() возвращает метаданные для ссылки в группе согласно указанному field или index и указанному порядку. Ссылка, по которой должна быть возвращена информация, определяется \p idx_type, `order`,  и `n` следующим образом:

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1294)

  Источник: [H5Lpublic.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L740) · [H5Lpublic.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c748d0faaa290de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146)

  H5Lget_name_by_idx() извлекает имя \Emph{n}-й ссылки в группе в соответствии с указанным порядком `order` в указанном field или index `idx_type.`.

  **Результат:** Возвращает размер имени ссылки в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146):**

  ```lm2
  document\hdf5\hdf5\H5Lget_name_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1480)

  Источник: [H5Lpublic.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L793) · [H5Lpublic.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ce6a36ad0305f85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267)

  H5Lget_val() возвращает значение ссылки `name.` Для символических ссылок это путь, на который указывает ссылка, включая нулевой знак завершения. Для внешних и определяемых пользователем ссылок это buffer ссылок.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val(input_loc_id input_name input_buf input_size input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1014)

  Источник: [H5Lpublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L462) · [H5Lpublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_10a142a85c9fcb6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119)

  H5Lget_val_by_idx() извлекает значение \Emph{n}-й ссылки в группе в соответствии с указанным порядком `order` в index `index.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_buf input_size input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1071)

  Источник: [H5Lpublic.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L516) · [H5Lpublic.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bf18b32bad06ab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379)

  H5Lis_registered() проверяет, зарегистрирован ли в данный момент пользовательский class ссылки либо библиотекой HDF5, либо пользователем с помощью H5Lregister().

  **Результат:** \htri_t

  true, если class ссылки зарегистрирован; false, если он не зарегистрирован FAIL в случае ошибки (если class не является допустимым class UD ID).

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379):**

  ```lm2
  document\hdf5\hdf5\H5Lis_registered(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1443)

  Источник: [H5L.c:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1430) · [H5Lpublic.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_db7806935c35e4b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104)

  \op_data H5Literate1() перебирает ссылки в файле или группе `group_id` в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate1() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104):**

  ```lm2
  document\hdf5\hdf5\H5Literate1(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-140)

  Источник: [H5Ldeprec.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L119) · [H5Lpublic.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5399d02eef560e70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133)

  \op_data H5Literate2() перебирает ссылки в файле или группе `group_id` в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate2() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133):**

  ```lm2
  document\hdf5\hdf5\H5Literate2(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1614)

  Источник: [H5L.c:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1595) · [H5Lpublic.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b01970fa83e27a47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857)

  ------------------------------------------------------------------------- function: H5Literate_async

  **Результат:** Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857):**

  ```lm2
  document\hdf5\hdf5\H5Literate_async(input_app_file input_app_func input_app_line input_group_id input_idx_type input_order input_idx_p input_op input_op_data input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1646)

  Источник: [H5L.c:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1629) · [H5Lpublic.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_511a62db952c38f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270)

  \op_data \lapl_id

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name1(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-223)

  Источник: [H5Ldeprec.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L202) · [H5Lpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24e159476e92df86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207)

  \op_data \lapl_id H5Literate_by_name2()  перебирает ссылки в группе, указанной `loc_id` и `group_name`, в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate_by_name2() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name2(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1698)

  Источник: [H5L.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1678) · [H5Lpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_68877df5c3ebe8aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537)

  H5Lmove() перемещает ссылку внутри файла HDF5. Исходная ссылка src_name удалена из `src_loc`, а новая ссылка dst_name вставлена ​​в dst_loc. Это изменение выполняется как atomic операция.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537):**

  ```lm2
  document\hdf5\hdf5\H5Lmove(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-90)

  Источник: [H5L.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L75) · [H5Lpublic.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_623d52c2e35f12c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991)

  H5Lregister() регистрирует class пользовательских ссылок или изменяет поведение существующего class.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           H5L_TYPE_COMPLEX_A = 73
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991):**

  ```lm2
  document\hdf5\hdf5\H5Lregister(input_cls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1359)

  Источник: [H5L.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1342) · [H5Ldevelop.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84071a3991ca5ddb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819)

  H5Lunpack_elink_val() декодирует информацию о внешней ссылке, возвращаемую H5Lget_val(), в buffer `ext_linkval`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819):**

  ```lm2
  document\hdf5\hdf5\H5Lunpack_elink_val(input_ext_linkval input_link_size input_flags input_filename input_obj_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1930)

  Источник: [H5L.c:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1909) · [H5Lpublic.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_944358771bd84cf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366)

  H5Lunregister() отменяет регистрацию class пользовательских ссылок, предотвращая их прохождение, запросы, перемещение и т. д.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366):**

  ```lm2
  document\hdf5\hdf5\H5Lunregister(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1412)

  Источник: [H5L.c:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1399) · [H5Ldevelop.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca89e88663c4c2fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937)

  \op_data

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit1(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-494)

  Источник: [H5Ldeprec.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L466) · [H5Lpublic.h:1765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be13dfbe4d30ffb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964)

  \op_data H5Lvisit2() — это рекурсивная итерационная function для посещения всех ссылок внутри и ниже группы в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций по всем этим ссылкам или динамически выбранному подмножеству. Для нерекурсивного обхода member группы см. H5Literate2().

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit2(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1779)

  Источник: [H5L.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1753) · [H5Lpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7cefee2c8796f81e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660)

  \op_data \lapl_id

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name1(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ldeprec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-583)

  Источник: [H5Ldeprec.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L555) · [H5Lpublic.h:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5126d8ade20a5436).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687)

  \op_data \lapl_id

  **Результат:** \herr_t

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name2(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5L.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1853)

  Источник: [H5L.c:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1827) · [H5Lpublic.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_18ef63573bac9a4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299)

  ------------------------------------------------------------------------- H5Oare_mdc_flushes_disabled() определяет, отключена ли для object HDF5 (dataset, группы, зафиксированного datatype) очистка записей метаданных.

  **Результат:** Для `are_disabled` будет установлено значение `1`, если для object отключены сбросы, и `0`, если для него не отключены сбросы.
  \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299):**

  ```lm2
  document\hdf5\hdf5\H5Oare_mdc_flushes_disabled(input_object_id input_are_disabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2167)

  Источник: [H5O.c:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2152) · [H5Opublic.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08462fdad1a7b0ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400)

  ------------------------------------------------------------------------- function: H5Oclose

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400):**

  ```lm2
  document\hdf5\hdf5\H5Oclose(input_object_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1910)

  Источник: [H5O.c:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1895) · [H5Opublic.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fbfd165df4c4c5b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971)

  ------------------------------------------------------------------------- function: H5Oclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971):**

  ```lm2
  document\hdf5\hdf5\H5Oclose_async(input_app_file input_app_func input_app_line input_object_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1937)

  Источник: [H5O.c:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1927) · [H5Opublic.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fd2614a95850358).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496)

  --------------------------------------------------------- H5Ocopy() копирует группу, dataset или зафиксированный datatype, указанный `src_name`, из файла или группы, указанных src_loc_id, в место назначения `dst_loc_id.`

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy(input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-527)

  Источник: [H5O.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L452) · [H5Opublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef43d33d729d0710).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407)

  ------------------------------------------------------------------------- function: H5Ocopy_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy_async(input_app_file input_app_func input_app_line input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-552)

  Источник: [H5O.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L542) · [H5Opublic.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1232e2e5aeb30201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409)

  ------------------------------------------------------------------------- function: H5Odecr_refcount

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409):**

  ```lm2
  document\hdf5\hdf5\H5Odecr_refcount(input_object_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-954)

  Источник: [H5O.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L936) · [H5Opublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cac2dd5d7b073388).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420)

  ------------------------------------------------------------------------- H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes()  и связанные с ним function очистки могут использоваться для управления очисткой записей из cache метаданных файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420):**

  ```lm2
  document\hdf5\hdf5\H5Odisable_mdc_flushes(input_object_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2022)

  Источник: [H5O.c:2010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2010) · [H5Opublic.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1456)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7c3bfe7818211158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431)

  ------------------------------------------------------------------------- H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes()  и связанные с ним function очистки могут использоваться для управления очисткой записей из cache метаданных файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431):**

  ```lm2
  document\hdf5\hdf5\H5Oenable_mdc_flushes(input_object_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2092)

  Источник: [H5O.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2080) · [H5Opublic.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edc88602ee9883b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337)

  --------------------------------------------------------- H5Oexists_by_name() позволяет приложению определить, разрешается ли ссылка `name` в группе или файле, указанном с помощью `loc_id`, в object HDF5 для открытия или ссылка висит. Ссылка может быть любого type, но жесткие ссылки всегда преобразуются в object и не требуют проверки.

  **Результат:** Возвращает положительное значение, если object, на который указывает комбинация `loc_id` и `name`, существует.
  Возвращает 0, если object, на который указывает комбинация `loc_id` и `name`, не существует.
  Возвращает отрицательное значение в случае сбоя function.

  Успех: верно/неверно
  Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337):**

  ```lm2
  document\hdf5\hdf5\H5Oexists_by_name(input_loc_id input_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-999)

  Источник: [H5O.c:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L988) · [H5Opublic.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3b340ab16c5b472).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377)

  ------------------------------------------------------------------------- function: H5Oflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377):**

  ```lm2
  document\hdf5\hdf5\H5Oflush(input_obj_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-632)

  Источник: [H5O.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L622) · [H5Opublic.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83f00433a10bca4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949)

  ------------------------------------------------------------------------- function: H5Oflush_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949):**

  ```lm2
  document\hdf5\hdf5\H5Oflush_async(input_app_file input_app_func input_app_line input_obj_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-656)

  Источник: [H5O.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L646) · [H5Opublic.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a9d2d789b418c14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521)

  ------------------------------------------------------------------------- H5Oget_comment() извлекает комментарий для указанного object в buffer `comment.`

  **Результат:** В случае успеха возвращает количество символов в комментарии, не включая знак завершения `NULL`, или ноль (`0`), если у object нет комментариев. Возвращаемое значение может быть больше, чем `bufsize.`. В противном случае возвращается отрицательное значение.

  **Форма вызова [`H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment(input_obj_id input_comment input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1574)

  Источник: [H5Opublic.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1043) · [H5Opublic.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0815762e743e7333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328)

  ------------------------------------------------------------------------- H5Oget_comment_by_name() извлекает комментарий для object в buffer `comment.`

  **Результат:** В случае успеха возвращает количество символов в комментарии, не включая знак завершения `NULL`, или ноль (`0`), если у object нет комментариев. Возвращаемое значение может быть больше `bufsize.`. В противном случае возвращается отрицательное значение.

  **Форма вызова [`H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment_by_name(input_loc_id input_name input_comment input_bufsize input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1627)

  Источник: [H5Opublic.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1083) · [H5Opublic.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12861e848a603282).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084)

  ------------------------------------------------------------------------- H5Oget_info1() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info1(input_loc_id input_oinfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-418)

  Источник: [H5Opublic.h:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1825) · [H5Opublic.h:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9a13f51b0d192b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103)

  ------------------------------------------------------------------------ H5Oget_info2() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo` , H5O_info1_t `struct.` . Этот type `struct` описан в H5Oget_info1().

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info2(input_loc_id input_oinfo input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-595)

  Источник: [H5Opublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1955) · [H5Opublic.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5988cd436d6e301).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121)

  ------------------------------------------------------------------------- H5Oget_info3() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info3(input_loc_id input_oinfo input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1056)

  Источник: [H5Opublic.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L472) · [H5Opublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3d94c463d9bbb77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-529)

  Источник: [H5Opublic.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1910) · [H5Opublic.h:1952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9b6e86efbae1a570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-710)

  Источник: [H5Opublic.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2037) · [H5Opublic.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_125c821ecda578eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx3(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1218)

  Источник: [H5Opublic.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L566) · [H5Opublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cf8a053a0b36357c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157)

  ------------------------------------------------------------------------ H5Oget_info_by_name1() определяет местоположение и имя object, `loc_id` и `name` соответственно, и извлекает метаданные, описывающие этот object в `oinfo`, H5O_info1_t `struct.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name1(input_loc_id input_name input_oinfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-468)

  Источник: [H5Opublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1871) · [H5Opublic.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1847d993ceb21a99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180)

  ------------------------------------------------------------------------ H5Oget_info_by_name2() определяет местоположение и имя object, `loc_id` и имя соответственно, и извлекает метаданные, описывающие этот object в `oinfo`, H5O_info1_t `struct.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name2(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-646)

  Источник: [H5Opublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1997) · [H5Opublic.h:2034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe8e5af23855db88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203)

  ------------------------------------------------------------------------ H5Oget_info_by_name3() определяет местоположение и имя object, loc_id и `name` соответственно, и извлекает метаданные, описывающие этот object, в `oinfo`, структуре H5O_info2_t.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name3(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1150)

  Источник: [H5Opublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L515) · [H5Opublic.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f52c6e782c20e662).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691)

  **Форма вызова [`H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_oinfo input_fields input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1175)

  Источник: [H5Opublic.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L558) · [H5Opublic.h:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bacc3378e0e24800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156)

  ------------------------------------------------------------------------- H5Oget_native_info() извлекает информацию о собственном format файла для object, указанного `loc_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info(input_loc_id input_oinfo input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1281)

  Источник: [H5Opublic.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L613) · [H5Opublic.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_457fc4ac49df69fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1394)

  Источник: [H5Opublic.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L676) · [H5Opublic.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a52864e69c845ef2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225)

  ------------------------------------------------------------------------- H5Oget_native_info_by_name() извлекает информацию о собственном format файла для object, указанного `loc_id`, и имени \p name.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_name(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1331)

  Источник: [H5Opublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L643) · [H5Opublic.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e25029acc1a6d278).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440)

  ------------------------------------------------------------------------- function: H5Oincr_refcount

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440):**

  ```lm2
  document\hdf5\hdf5\H5Oincr_refcount(input_object_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-902)

  Источник: [H5O.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L884) · [H5Opublic.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b1ce120d7ea4f8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010)

  ------------------------------------------------------------------------- H5Olink() создает новую жесткую ссылку на object в файле HDF5. new_loc_id и \p `new_link_name` указывают расположение и имя новой ссылки, а `object_id` идентифицирует object, на который указывает ссылка.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c

       // Creates a link creation property list (LCPL).
       hid_t lcpl_id = H5Pcreate(H5P_LINK_CREATE);

       // Sets "create missing intermediate groups" property in that LCPL.
       int status = H5Pset_create_intermediate_group(lcpl_id, true);

       // Creates a group without linking it into the file structure.
       hid_t gid  = H5Gcreate_anon(file_id, H5P_DEFAULT, H5P_DEFAULT);

       // Links group into file structure.
       status = H5Olink(gid, file_id, "/A/B01/C", lcpl_id, H5P_DEFAULT);

  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010):**

  ```lm2
  document\hdf5\hdf5\H5Olink(input_obj_id input_new_loc_id input_new_name input_lcpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-805)

  Источник: [H5O.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L786) · [H5Opublic.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89b3bdb19e326fab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286)

  --------------------------------------------------------- H5Oopen() открывает группу, dataset или зафиксированный (именованный) datatype, указанный местоположением `loc_id` и именем пути `name`, в файле HDF5.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286):**

  ```lm2
  document\hdf5\hdf5\H5Oopen(input_loc_id input_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-150)

  Источник: [H5O.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L129) · [H5Opublic.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b49676ff35e602c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520)

  ------------------------------------------------------------------------- function: H5Oopen_async

  **Результат:** Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-175)

  Источник: [H5O.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L164) · [H5Opublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4476a9829db0f5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884)

  --------------------------------------------------------- H5Oopen_by_addr() открывает группу, dataset или зафиксированный (именованный) datatype, используя его адрес в файле HDF5, `addr.` Результирующий открытый object идентичен object, открытому с помощью H5Oopen(), и должен быть закрыт с помощью H5Oclose() или function закрытия, зависящей от type object (например, H5Gclose()), когда он больше не нужен.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_addr(input_loc_id input_addr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-349)

  Источник: [H5Odeprec.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L316) · [H5Opublic.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b1bf348a5dee933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811)

  -------------------------------------------------------------------------

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-273)

  Источник: [H5O.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L252) · [H5Opublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_af2b16373e91b905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926)

  ------------------------------------------------------------------------- function: H5Oopen_by_idx_async

  **Результат:** Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-300)

  Источник: [H5O.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L289) · [H5Opublic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_91617250828870a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351)

  ------------------------------------------------------------------------ H5Oopen_by_token() открывает object, указанный идентификатором object `loc_id` и token object `token.`.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_token(input_loc_id input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-346)

  Источник: [H5O.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L335) · [H5Opublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88d47aa921d34aee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453)

  ------------------------------------------------------------------------- function: H5Orefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh(input_oid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-733)

  Источник: [H5O.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L723) · [H5Opublic.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c7dfc68ec594289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994)

  ------------------------------------------------------------------------- function: H5Orefresh_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh_async(input_app_file input_app_func input_app_line input_oid input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-757)

  Источник: [H5O.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L747) · [H5Opublic.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_801f3410be3e948d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435)

  ------------------------------------------------------------------------- H5Oset_comment() устанавливает комментарий для указанного object в содержимое `comment.` Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment(input_obj_id input_comment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1465)

  Источник: [H5O.c:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1450) · [H5Opublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1aa524728fdec25b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733)

  ------------------------------------------------------------------------- H5Oset_comment_by_name() устанавливает комментарий для указанного object в содержимое `comment.` Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment_by_name(input_loc_id input_name input_comment input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1517)

  Источник: [H5O.c:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1502) · [H5Opublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9c318b6b1739e58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679)

  --------------------------------------------------------- H5Otoken_cmp() сравнивает два token object соединителя VOL, `token1` и `token2`, для идентификатора файла или группы, указанного `loc_id.`. Оба token object должны относиться к одному и тому же class соединителя VOL.

  **Результат:** \herr_t

  Успех: неотрицательный, с *cmp_value, установленным в положительное значение, если token1 больше, чем token2, отрицательное, если token2 больше, чем token1, и ноль, если token1 и token2 равны.
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_cmp(input_loc_id input_token1 input_token2 input_cmp_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2224)

  Источник: [H5O.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2208) · [H5Opublic.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aafac30717fbe8f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245)

  ------------------------------------------------------------------------ H5Otoken_from_str() десериализует string `token_str` в token object соединителя `token` для object, указанного идентификатором местоположения `loc_id.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_from_str(input_loc_id input_token_str input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2295)

  Источник: [H5O.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2284) · [H5Opublic.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84f0eb3c5c55c54d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699)

  ------------------------------------------------------------------------- H5Otoken_to_str() сериализует token object соединителя, указанный token и идентификатором местоположения object `loc_id`, в string `token_str.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_to_str(input_loc_id input_token input_token_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2256)

  Источник: [H5O.c:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2245) · [H5Opublic.h:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d988d4ee553955de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit1(input_obj_id input_idx_type input_order input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-794)

  Источник: [H5Odeprec.c:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L764) · [H5Opublic.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22f8ea0d7cf02773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit2(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-986)

  Источник: [H5Odeprec.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L953) · [H5Opublic.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_43aa59222ebe92b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit3(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1709)

  Источник: [H5O.c:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1676) · [H5Opublic.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_655d5d3ed8e9ee48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name1(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-883)

  Источник: [H5Odeprec.c:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L853) · [H5Opublic.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1913ce2a42f0d512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name2(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Odeprec.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-1080)

  Источник: [H5Odeprec.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L1047) · [H5Opublic.h:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7506c65d8b7907f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name3(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5O.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1788)

  Источник: [H5O.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1755) · [H5Opublic.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9a9549fa5cba494).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L58822)

  ------------------------------------------------------------------------- function: H5open

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5open`](../../docs/core_catalog/bindings/document.lm2#L58822):**

  ```lm2
  document\hdf5\hdf5\H5open()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1060)

  Источник: [H5.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1047) · [H5public.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0cf92d0ab7df8823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372)

  ------------------------------------------------------------------------- H5LTfind_attribute() определяет, существует ли атрибут с именем name, прикрепленный к object, указанному `loc_id.`.

  **Результат:** \htri_t

  Значение htri_t, приведенное к herr_t.
  Существует: Положительный Не существует: 0
  Ошибка: отрицательный
  -------------------------------------------------------------------------

  **Форма вызова [`H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_attribute(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1719)

  Источник: [H5LT.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1701) · [H5LTpublic.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49844accc28ae356).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841)

  ------------------------------------------------------------------------- H5LTget_attribute() считывает атрибут с именем attr_name с type memory `mem_type_id.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Частная function

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute(input_loc_id input_obj_name input_attr_name input_mem_type_id input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3213)

  Источник: [H5LT.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3200) · [H5LTpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a9db66a5540eb44b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909)

  --------------------------------------------------------- H5LTget_attribute_char() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype атрибута — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_char(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2958)

  Источник: [H5LT.c:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2946) · [H5LTpublic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d301b7ee27059bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943)

  ------------------------------------------------------------------------ H5LTget_attribute_double() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_double(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3191)

  Источник: [H5LT.c:3178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3178) · [H5LTpublic.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00c8ba705d509402).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964)

  ------------------------------------------------------------------------ H5LTget_attribute_float() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_float(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3169)

  Источник: [H5LT.c:3156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3156) · [H5LTpublic.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3e86e52d91d5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989)

  --------------------------------------------------------- H5LTget_attribute_info() получает информацию об атрибуте с именем `attr_name`, прикрепленном к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_info(input_loc_id input_obj_name input_attr_name input_dims input_type_class input_type_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1796)

  Источник: [H5LT.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1785) · [H5LTpublic.h:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30c19df4bb348ee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010)

  ------------------------------------------------------------------------ H5LTget_attribute_int() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_int(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3042)

  Источник: [H5LT.c:3030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3030) · [H5LTpublic.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0e12a23197838e81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051)

  ------------------------------------------------------------------------ H5LTget_attribute_long() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3084)

  Источник: [H5LT.c:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3072) · [H5LTpublic.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8652be12e5178c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071)

  ------------------------------------------------------------------------- H5LTget_attribute_long_long() считывает атрибут, указанный `loc_id` и `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Эта function добавлена для поддержки type INTEGER*8 Fortran.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3105)

  Источник: [H5LT.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3093) · [H5LTpublic.h:1219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2eb4769470dac858).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030)

  ------------------------------------------------------------------------- H5LTget_attribute_ndims() получает размерность атрибута с именем `attr_name`, который прикреплен к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ndims(input_loc_id input_obj_name input_attr_name input_rank)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1735)

  Источник: [H5LT.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1724) · [H5LTpublic.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f80d89350f3ba01b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092)

  ------------------------------------------------------------------------ H5LTget_attribute_short() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_short(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3000)

  Источник: [H5LT.c:2988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2988) · [H5LTpublic.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d5692f652873efb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922)

  --------------------------------------------------------- H5LTget_attribute_string() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype — string.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_string(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2918)

  Источник: [H5LT.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2905) · [H5LTpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_358af2c73d634372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113)

  ------------------------------------------------------------------------ H5LTget_attribute_uchar() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uchar(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2979)

  Источник: [H5LT.c:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2967) · [H5LTpublic.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78d863ae25dcc299).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134)

  ------------------------------------------------------------------------ H5LTget_attribute_uint() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uint(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3063)

  Источник: [H5LT.c:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3051) · [H5LTpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17fef9c184677078).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176)

  ------------------------------------------------------------------------ H5LTget_attribute_ullong() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_ULLONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ullong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3147)

  Источник: [H5LT.c:3135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3135) · [H5LTpublic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25607b0246e7b4a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155)

  ------------------------------------------------------------------------ H5LTget_attribute_ulong() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ulong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3126)

  Источник: [H5LT.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3114) · [H5LTpublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffd77b2375352322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197)

  ------------------------------------------------------------------------ H5LTget_attribute_ushort() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ushort(input_loc_id input_obj_name input_attr_name input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3021)

  Источник: [H5LT.c:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3009) · [H5LTpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fad2765401dc32bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451)

  --------------------------------------------------------- H5LTset_attribute_char() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_char(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1441)

  Источник: [H5LT.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1428) · [H5LTpublic.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a4553cc69046b51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475)

  --------------------------------------------------------- H5LTset_attribute_double() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_double(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1691)

  Источник: [H5LT.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1678) · [H5LTpublic.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_43b17b62d58dec84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500)

  --------------------------------------------------------- H5LTset_attribute_float() создает и записывает числовой атрибут с плавающей запятой с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_float(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1668)

  Источник: [H5LT.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1655) · [H5LTpublic.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31cfcb19c140482).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524)

  --------------------------------------------------------- H5LTset_attribute_int() создает и записывает числовой integer атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_int(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1533)

  Источник: [H5LT.c:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1520) · [H5LTpublic.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04d0369a77f20e2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548)

  --------------------------------------------------------- H5LTset_attribute_long() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1578)

  Источник: [H5LT.c:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1565) · [H5LTpublic.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_385d4bc0f13193ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571)

  --------------------------------------------------------- H5LTset_attribute_long_long() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Эта function была добавлена для поддержки атрибутов type long long.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1600)

  Источник: [H5LT.c:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1587) · [H5LTpublic.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f21180f7bdc0339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595)

  --------------------------------------------------------- H5LTset_attribute_short() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_short(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1487)

  Источник: [H5LT.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1474) · [H5LTpublic.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2e6e8f2ed5f6dd0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404)

  ------------------------------------------------------------------------ H5LTset_attribute_string() создает и записывает строковый атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Если атрибут уже существует, он перезаписывается.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Если атрибут уже существует, он перезаписывается.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_string(input_loc_id input_obj_name input_attr_name input_attr_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1287)

  Источник: [H5LT.c:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1274) · [H5LTpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d0855886ff5c1c42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619)

  --------------------------------------------------------- H5LTset_attribute_uchar() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uchar(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1464)

  Источник: [H5LT.c:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1451) · [H5LTpublic.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ec740e4a4a024f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643)

  --------------------------------------------------------- H5LTset_attribute_uint() создает и записывает числовой integer атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_UINT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uint(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1555)

  Источник: [H5LT.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1542) · [H5LTpublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08440ccf5aea15ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689)

  --------------------------------------------------------- H5LTset_attribute_ullong() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ullong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1645)

  Источник: [H5LT.c:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1633) · [H5LTpublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e26f285dddd21ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667)

  --------------------------------------------------------- H5LTset_attribute_ulong() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ulong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1623)

  Источник: [H5LT.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1610) · [H5LTpublic.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c873a38ad47bf80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713)

  --------------------------------------------------------- H5LTset_attribute_ushort() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ushort(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1510)

  Источник: [H5LT.c:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1497) · [H5LTpublic.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e7710ac339adc921).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483)

  -------------------------------------------------------------------------- H5Rcopy() создает копию существующей ссылки. src_ref_ptr указывает на ссылку для копирования, а `dst_ref_ptr` — pointer на ссылку назначения.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483):**

  ```lm2
  document\hdf5\hdf5\H5Rcopy(input_src_ref_ptr input_dst_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-459)

  Источник: [H5R.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L449) · [H5Rpublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6412a7822293f74f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424)

  ------------------------------------------------------------------------- H5Rcreate() создает ссылку `ref` type, указанного в ref_type, указывающую на object `name`, расположенный по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate(input_ref input_loc_id input_name input_ref_type input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-393)

  Источник: [H5Rdeprec.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L380) · [H5Rpublic.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc854e55f93d7a87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865)

  ------------------------------------------------------------------------- H5Rcreate_attr() создает ссылку `ref_ptr`, указывающую на атрибут с именем `attr_name` и прикрепленную к object с именем `name`, расположенному по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_attr(input_loc_id input_name input_attr_name input_oapl_id input_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-273)

  Источник: [H5R.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L262) · [H5Rpublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4bfd163260c03c5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846)

  ------------------------------------------------------------------------- H5Rcreate_object() создает ссылку, указывающую на object с именем `name`, расположенный по адресу `loc_id.` parameter \p loc_id и `name` используются для поиска object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_object(input_loc_id input_name input_oapl_id input_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-78)

  Источник: [H5R.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L67) · [H5Rpublic.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7566a7d5c6d5edb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759)

  ------------------------------------------------------------------------- H5Rcreate_region() создает ссылку `ref_ptr`, указывающую на область, представленную `space_id` внутри object с именем name, расположенного по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_region(input_loc_id input_name input_space_id input_oapl_id input_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-173)

  Источник: [H5R.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L161) · [H5Rpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8291f651bb445c63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422)

  ------------------------------------------------------------------------- Учитывая ссылку `ref` на object или область в object, H5Rdereference1() открывает этот object и возвращает идентификатор.

  **Результат:** Возвращает идентификатор object, на который ссылаются, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference1(input_obj_id input_ref_type input_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-318)

  Источник: [H5Rdeprec.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L306) · [H5Rpublic.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfcb930f0f3a3811).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942)

  -------------------------------------------------------------------------- Учитывая ссылку `ref` на object или область в object, H5Rdereference2() открывает этот object и возвращает идентификатор.

  **Результат:** Возвращает идентификатор object, на который ссылаются, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference2(input_obj_id input_oapl_id input_ref_type input_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-585)

  Источник: [H5Rdeprec.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L573) · [H5Rpublic.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b081152554744744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на object, регион или атрибут, прикрепленный к object, H5Rdestroy() освобождает выделенные ресурсы из предыдущего вызова создания.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947):**

  ```lm2
  document\hdf5\hdf5\H5Rdestroy(input_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-370)

  Источник: [H5R.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L359) · [H5Rpublic.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0fd38889d2bf4573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008)

  ---------------------------------------------------------- H5Requal() определяет, указывают ли две ссылки на один и тот же object, регион или атрибут.

  **Результат:** Возвращает положительное значение, если ссылки равны. Возвращает 0, если ссылки не равны. Возвращает отрицательное значение в случае сбоя function.

  true, если равно, false, если не равно, FAIL, если ошибка

  -------------------------------------------------------------------------

  **Форма вызова [`H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008):**

  ```lm2
  document\hdf5\hdf5\H5Requal(input_ref1_ptr input_ref2_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-431)

  Источник: [H5R.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L421) · [H5Rpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d20f3ce33258087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500)

  -------------------------------------------------------------------------- H5Rget_attr_name() извлекает имя атрибута для ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** Возвращает длину имени в случае успеха, в противном случае — отрицательное значение.

  **Форма вызова [`H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500):**

  ```lm2
  document\hdf5\hdf5\H5Rget_attr_name(input_ref_ptr input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1204)

  Источник: [H5Rpublic.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L577) · [H5Rpublic.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ae3cd88f7b0bf04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511)

  ------------------------------------------------------------------------- H5Rget_file_name() извлекает имя файла для object, региона или ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** Возвращает длину имени в случае успеха, в противном случае — отрицательное значение.

  **Форма вызова [`H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511):**

  ```lm2
  document\hdf5\hdf5\H5Rget_file_name(input_ref_ptr input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1038)

  Источник: [H5Rpublic.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L514) · [H5Rpublic.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bdb2731ef5017844).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466)

  ------------------------------------------------------------------------- H5Rget_name() извлекает имя object, идентифицированного `ref.`\n loc_id используется для идентификации файла, содержащего ссылку. Это может быть идентификатор файла, содержащего ссылку, или идентификатор любого object в этом файле.

  **Результат:** В случае успеха возвращает длину имени, возвращая 0 (ноль), если с идентификатором не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466):**

  ```lm2
  document\hdf5\hdf5\H5Rget_name(input_loc_id input_ref_type input_ref input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-764)

  Источник: [H5Rpublic.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L911) · [H5Rpublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dc5f83ecef2bd77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193)

  ------------------------------------------------------------------------- H5Rget_obj_name() извлекает имя object для object, региона или ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** В случае успеха возвращает длину имени, возвращая 0 (ноль), если с идентификатором не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_name(input_ref_ptr input_rapl_id input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1117)

  Источник: [H5Rpublic.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L537) · [H5Rpublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5294e94946740633).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405)

  -------------------------------------------------------------------------- Учитывая ссылку на object, `ref`, H5Rget_obj_type1()  возвращает type object, на который ссылается.

  **Результат:** Возвращает допустимый type object в случае успеха; в противном случае возвращает отрицательное значение (`H5G_UNKNOWN`).

  Успех: type object (как определено в H5Gpublic.h).
  Ошибка: H5G_UNKNOWN.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type1(input_id input_ref_type input_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-244)

  Источник: [H5Rdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L233) · [H5Rpublic.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f839787971986d15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441)

  -------------------------------------------------------------------------- По ссылке на object `ref` функция H5Rget_obj_type2() определяет type этого object и записывает его в `obj_type.`

  **Результат:** \herr_t

  **Форма вызова [`H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type2(input_id input_ref_type input_ref input_obj_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-515)

  Источник: [H5Rpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L775) · [H5Rpublic.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_201a048f199d1443).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172)

  -------------------------------------------------------------------------- Учитывая ссылку, `ref_ptr`, H5Rget_obj_type3()  извлекает type object, на который ссылается, в `obj_type.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type3(input_ref_ptr input_rapl_id input_obj_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-960)

  Источник: [H5Rpublic.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L482) · [H5Rpublic.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2b3c2f66cc3db421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387)

  ------------------------------------------------------------------------- H5Rget_region() создает копию dataspace dataset, на который указывает ссылка на регион, `ref`, и определяет выборку, соответствующую выборке, на которую указывает ссылка, в копии dataspace.

  **Результат:** В случае успеха возвращает действительный идентификатор dataspace; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387):**

  ```lm2
  document\hdf5\hdf5\H5Rget_region(input_dataset input_ref_type input_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Rdeprec.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-664)

  Источник: [H5Rdeprec.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L651) · [H5Rpublic.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8137866d34dcd668).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021)

  -------------------------------------------------------------------------- Учитывая ссылку, `ref_ptr`, H5Rget_type()  возвращает type ссылки.

  **Результат:** Возвращает допустимый ссылочный type в случае успеха; в противном случае возвращается #H5R_BADTYPE.

  type ссылки / H5R_BADTYPE при сбое

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021):**

  ```lm2
  document\hdf5\hdf5\H5Rget_type(input_ref_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-402)

  Источник: [H5R.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L391) · [H5Rpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_65f24dde11a8fc54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на атрибут, прикрепленный к object, H5Ropen_attr() открывает атрибут, прикрепленный к этому object, и возвращает идентификатор.

  **Результат:** \hid_t{атрибут}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr(input_ref_ptr input_rapl_id input_aapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-891)

  Источник: [H5R.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L880) · [H5Rpublic.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_39f9bce49d23b9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368)

  ------------------------------------------------------------------------- function: H5Ropen_attr_async

  **Результат:** Атрибут ID в случае успеха/H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_aapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-915)

  Источник: [H5R.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L905) · [H5Rpublic.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4cf496cbe6a4e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на object, область в object или атрибут, прикрепленный к object, H5Ropen_object() открывает этот object и возвращает идентификатор.

  **Результат:** \hid_t{object}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-556)

  Источник: [H5R.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L545) · [H5Rpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_47749eeedef0073e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395)

  ------------------------------------------------------------------------- function: H5Ropen_object_async

  **Результат:** Действителен ID в случае успеха / H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-580)

  Источник: [H5R.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L570) · [H5Rpublic.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_070c439cde390186).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155)

  ---------------------------------------------------------- H5Ropen_region() создает копию dataspace dataset, на который указывает ссылка на регион, `ref_ptr`, и определяет выборку, соответствующую выборке, на которую указывает `ref_ptr`, в копии dataspace.

  **Результат:** \hid_t{dataspace}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-722)

  Источник: [H5R.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L710) · [H5Rpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8bcb422f308af5f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412)

  ------------------------------------------------------------------------- function: H5Ropen_region_async

  **Результат:** Действителен ID в случае успеха / H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5R.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-746)

  Источник: [H5R.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L736) · [H5Rpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_60c00ea7607d48b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434)

  H5resize_memory() принимает pointer на существующий buffer и изменяет его размер в соответствии со значением в `size.`. При необходимости buffer перераспределяется. Если `size` равен 0, buffer освобождается.

  **Результат:** В случае успеха возвращает pointer на измененный или перераспределенный buffer или возвращает NULL, если размер равен 0 (ноль).\n Возвращает NULL в случае ошибки.

  Успех: pointer на buffer измененного размера.

  Ошибка: NULL (input buffer не изменится)

  -------------------------------------------------------------------------

  **Форма вызова [`H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434):**

  ```lm2
  document\hdf5\hdf5\H5resize_memory(input_mem input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1209)

  Источник: [H5.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1181) · [H5public.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6bb82898f4ec092).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391)

  --------------------------------------------------------- Учитывая идентификатор datatype HDF5, эта function создает описание этого datatype в format языка `lang_type`. Предварительный вызов H5LTdtype_to_text() может быть выполнен для определения размера необходимого buffer с помощью NULL, переданного для `str.`. Это значение возвращается как `len.`. Это значение затем можно присвоить len для второго вызова H5Ttype_to_text(), который получит фактическое текстовое описание для datatype.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391):**

  ```lm2
  document\hdf5\hdf5\H5LTdtype_to_text(input_dtype input_str input_lang_type input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2170)

  Источник: [H5LT.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2158) · [H5LTpublic.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_76e76a58f8573b0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381)

  ------------------------------------------------------------------------- H5LTfind_dataset() определяет, существует ли dataset с именем name в группе, указанной `loc_id.`.

  **Результат:** \htri_t

  **Форма вызова [`H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_dataset(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1261)

  Источник: [H5LT.c:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1254) · [H5LTpublic.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ced92ca3a309c0dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419)

  ------------------------------------------------------------------------- H5LTget_dataset_info() извлекает информацию о dataset с именем `dset_name`, прикрепленном к object `loc_id.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.
  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_info(input_loc_id input_dset_name input_dims input_type_class input_type_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1139)

  Источник: [H5LT.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1129) · [H5LTpublic.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05ab50527db9faa1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455)

  ------------------------------------------------------------------------- H5LTget_dataset_ndims() получает размерность dataset с именем `dset_name`, который существует и прикреплен к object `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_ndims(input_loc_id input_dset_name input_rank)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1088)

  Источник: [H5LT.c:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1077) · [H5LTpublic.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80dc1dcb031e24da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002)

  ------------------------------------------------------------------------- H5LTmake_dataset() создает и записывает dataset с именем dset_name, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset(input_loc_id input_dset_name input_rank input_dims input_type_id input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-568)

  Источник: [H5LT.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L555) · [H5LTpublic.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6eda2c5be4da28c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868)

  ------------------------------------------------------------------------- H5LTmake_dataset_char() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_char(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-587)

  Источник: [H5LT.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L574) · [H5LTpublic.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fa8d161b7159f7fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890)

  ------------------------------------------------------------------------- H5LTmake_dataset_double() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_double(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-677)

  Источник: [H5LT.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L664) · [H5LTpublic.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_848dfc13a3d020fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912)

  ------------------------------------------------------------------------- H5LTmake_dataset_float() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_float(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-659)

  Источник: [H5LT.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L646) · [H5LTpublic.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5fa14e7bd95198f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934)

  ------------------------------------------------------------------------- H5LTmake_dataset_int() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_int(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-623)

  Источник: [H5LT.c:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L610) · [H5LTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1527de2a930f5f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956)

  ------------------------------------------------------------------------- H5LTmake_dataset_long() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_long(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-641)

  Источник: [H5LT.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L628) · [H5LTpublic.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_68943f2e03b7ca89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978)

  ------------------------------------------------------------------------- H5LTmake_dataset_short() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_short(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-605)

  Источник: [H5LT.c:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L592) · [H5LTpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b49e2cd8bef478f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311)

  ------------------------------------------------------------------------- H5LTmake_dataset_string() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-696)

  Источник: [H5LT.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L683) · [H5LTpublic.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3c935d2809ba84e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454)

  --------------------------------------------------------- H5LTopen_file_image() открывает образ файла HDF5, расположенный в системной memory по адресу, указанному buf_ptr, размером `buf_size.` H5LTopen_file_image() открывает образ файла с драйвером ядра #H5FD_CORE.

  **Результат:** Возвращает идентификатор файла в случае успеха; в противном случае возвращает отрицательное значение.

  Идентификатор файла, ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454):**

  ```lm2
  document\hdf5\hdf5\H5LTopen_file_image(input_buf_ptr input_buf_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-763)

  Источник: [H5LT.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L753) · [H5LTpublic.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5cef3082d4434b9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024)

  --------------------------------------------------------- H5LTpath_valid() проверяет достоверность `path` относительно идентификатора object `loc_id.`. Дополнительно можно установить check_object_valid, чтобы определить, разрешается ли конечный компонент `path` в object HDF5; в противном случае последний компонент представляет собой висячую ссылку.

  **Результат:** В случае успеха:
  Если для `check_object_valid` установлено значение `FALSE`:
  Возвращает `TRUE`, если путь действителен; в противном случае возвращается `FALSE.`. Если для `check_object_valid` установлено значение `TRUE`:
  Возвращает `TRUE`, если путь действителен и разрешается в object HDF5; в противном случае возвращается `FALSE.`.

  В случае ошибки возвращает отрицательное значение.

  **Форма вызова [`H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024):**

  ```lm2
  document\hdf5\hdf5\H5LTpath_valid(input_loc_id input_path input_check_object_valid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3403)

  Источник: [H5LTpublic.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1500) · [H5LTpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc10a94b9eb508c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824)

  --------------------------------------------------------- H5LTread_dataset() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset(input_loc_id input_dset_name input_type_id input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-927)

  Источник: [H5LT.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L916) · [H5LTpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d57659bc48ceda35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304)

  --------------------------------------------------------- H5LTread_dataset_char() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_char(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-943)

  Источник: [H5LT.c:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L932) · [H5LTpublic.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bba673e5a4e2b9ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347)

  --------------------------------------------------------- H5LTread_dataset_double() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_double(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1023)

  Источник: [H5LT.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1012) · [H5LTpublic.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_abff021d2f55fd41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366)

  --------------------------------------------------------- H5LTread_dataset_float() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_float(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1007)

  Источник: [H5LT.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L996) · [H5LTpublic.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_592ac9f53696884a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438)

  --------------------------------------------------------- H5LTread_dataset_int() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_int(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-975)

  Источник: [H5LT.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L964) · [H5LTpublic.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b9981bbd1536d56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500)

  --------------------------------------------------------- H5LTread_dataset_long() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_long(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-991)

  Источник: [H5LT.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L980) · [H5LTpublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee4c7fd88887449e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519)

  --------------------------------------------------------- H5LTread_dataset_short() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_short(input_loc_id input_dset_name input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-959)

  Источник: [H5LT.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L948) · [H5LTpublic.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f3d16f9eb41757bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286)

  --------------------------------------------------------- H5LTread_dataset_string() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_C_S1.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1039)

  Источник: [H5LT.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1028) · [H5LTpublic.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c45d6cd9120afc6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659)

  --------------------------------------------------------- Учитывая текстовое описание datatype, эта function создает datatype HDF5 и возвращает идентификатор datatype. Текстовое описание datatype должно соответствовать определению lang_type datatype HDF5. В настоящее время поддерживается только DDL(#H5LT_DDL). Полное определение datatype DDL HDF5 можно найти в главе `SPEC` Руководства пользователя HDF5</a>.

  **Результат:** Возвращает идентификатор datatype (неотрицательный) в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659):**

  ```lm2
  document\hdf5\hdf5\H5LTtext_to_dtype(input_text input_lang_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5LT.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1874)

  Источник: [H5LT.c:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1862) · [H5LTpublic.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ef6f99b43fffd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
