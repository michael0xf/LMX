# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datasets"></a>
## Наборы данных

Dataset связывает значения с типом элемента и dataspace. Чтение и запись сопоставляют выборку в файле с областью памяти; chunk-операции работают с отдельными блоками хранения.

### Шкалы измерений

| Аргументы | Назначение и использование |
| --- | --- |
| `did`, `dsid`, `dset_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `op_data`, `visitor`, `visitor_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `dst_buf` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `idx`, `dsid`, `label`, `dim`, `dimname`, `with_new_ref` | Номер измерения, его метка и dataset шкалы. Эти аргументы связывают размерность набора с описывающей её шкалой. |

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L40922)

  ------------------------------------------------------------------------- Определите масштаб измерения `dsid`, который будет связан с измерением `idx` dataset `did.`

  **Результат:** \herr_t

  Успех: SUCCEED
  Ошибка: FAIL.

  Ошибка, если: Неправильные argument. Если DSID не является масштабной шкалой. Если DID является масштабной шкалой (масштабная шкала не может иметь масштабов).

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSattach_scale(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L115) · [H5DSpublic.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c28e43967f3e2c0).

- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L40936)

  ------------------------------------------------------------------------- Если возможно, удаляет связь масштаба измерения `dsid` с измерением `idx` dataset `did.`. При этом удаляются записи в атрибутах #DIMENSION_LIST и #REFERENCE_LIST, как определено в разделе `subsec_dim_scales_spec_store` `H5DS_UG`.

  **Результат:** \herr_t

  Успех: SUCCEED
  Ошибка: FAIL.

  Ошибка, если: Неверные argument. dataset DID или DSID не существует.
  DSID не является масштабной шкалой. DSID не прикреплен к DID.
  Обратите внимание, что масштаб может быть связан с несколькими измерениями одного и того же dataset.
  Если да, то операция отсоединения удаляет только одну из ассоциаций — DID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSdetach_scale(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L726) · [H5DSpublic.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a1814225ac4680f).

- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L49172)

  -------------------------------------------------------------------------- Возвращает значение #DIMENSION_LABELS для измерения `idx` dataset `did`, если оно установлено. До `size` символов имени копируются в buffer `label.`. Если метка длиннее размера, она будет обрезана до нужного размера. Размер parameter устанавливается равным размеру возвращаемого `label.`.

  **Результат:** В случае успеха указывается размер метки или ноль, если метка не найдена.
  Отрицательно в случае неудачи.

  0, если этикетка не найдена, размер этикетки, если найдена, Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_label(did := input_did; idx := input_idx; label := input_label; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1978) · [H5DSpublic.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6a40b2c8be2b300).

- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L48666)

  ------------------------------------------------------------------------- H5DSget_num_scales() определяет, сколько dimension scale прикреплено к измерению `idx` dataset `did.`

  **Результат:** Возвращает количество масштабов измерений, связанных с `did`, в случае успеха, в противном случае возвращает отрицательное значение.

  Успех: количество чешуек
  Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_num_scales(did := input_did; idx := input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2363) · [H5DSpublic.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7c70ae63a6457ee4).

- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L47172)

  ------------------------------------------------------------------------- H5DSget_scale_name() извлекает атрибут имени для масштаба `did.`

  **Результат:** В случае успеха длина имени шкалы или ноль, если имя не найдено.
  Отрицательно в случае неудачи.

  размер имени, если найден, ноль, если не найден, Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSget_scale_name(did := input_did; name := input_name; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:2122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2122) · [H5DSpublic.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0fd128f704c2599a).

- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L40954)

  -------------------------------------------------------------------------- Сообщайте, если масштаб размера `dsid` в настоящее время прикреплен к размеру `idx` dataset `did.`

  **Результат:** \htri_t

  1: И DS, и pointer dataset соответствуют 0: один из них или оба не соответствуют FAIL (-1): error

  Ошибка, если: Неверные argument. Если DSID не является масштабной шкалой. Если DID является масштабной шкалой (масштабная шкала не может иметь масштабов).

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSis_attached(did := input_did; dsid := input_dsid; idx := input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1223) · [H5DSpublic.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7d411276bdc6ba6c).

- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L36468)

  ------------------------------------------------------------------------- H5DSis_scale() определяет, является ли `did` масштабом измерений, т. е. имеет class = "DIMENSION_SCALE").

  **Результат:** \htri_t

  1, is, 0, нет, FAIL, ошибка

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSis_scale(did := input_did)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:2238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L2238) · [H5DSpublic.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83b26a7b8da7a3c7).

- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L49195)

  ---------------------------------------------------------- H5DSiterate_scales() выполняет итерацию по масштабам, прикрепленным к измерению `dim` dataset `did.`. Для каждого масштаба в списке `visitor_data` и некоторая дополнительная информация, указанная ниже, передаются в function `visitor`. Итерация начинается с object `idx` в группе, а следующий элемент, который будет обработан operator, возвращается в `idx.`. Если `idx` равен NULL, то iterator начинается с первого member группы; поскольку в этом случае точка остановки не возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение.

  **Результат:** Возвращает return value последнего operator, если оно ненулевое, или ноль, если были обработаны все шкалы.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSiterate_scales(did := input_did; dim := input_dim; idx := input_idx; visitor := input_visitor; visitor_data := input_visitor_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1572) · [H5DSpublic.h:1032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L1032)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a600f0464de1016).

- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L49038)

  -------------------------------------------------------------------------- Устанавливает #DIMENSION_LABELS для измерения `idx` dataset `did.`. Если у измерения есть метка, новое значение заменяет старое.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSset_label(did := input_did; idx := input_idx; label := input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L1783) · [H5DSpublic.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69d38e326bd7d584).

- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L41512)

  -------------------------------------------------------------------------- dataset `dsid` преобразуется в dataset dimension scale, как определено выше. Создает атрибут CLASS, которому присвоено значение "DIMENSION_SCALE" и пустой атрибут #REFERENCE_LIST, как описано в разделе `subsec_dim_scales_spec_store` документа `H5DS_UG`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSset_scale(dsid := input_dsid; dimname := input_dimname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L58) · [H5DSpublic.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2c1c0d2767e2189c).

- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L46520)

  ---------------------------------------------------------- H5DSwith_new_ref() принимает любой идентификатор object и проверяет, используются ли новые ссылки для масштабов измерений. В настоящее время новые ссылки используются, когда терминальный разъем object VOL не является собственным (сквозной разъем, установленный поверх собственного разъема, все еще имеет собственный терминальный разъем и поэтому не учитывается), или когда H5_DIMENSION_SCALES_WITH_NEW_REF настроен с помощью параметра конфигурации.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DSwith_new_ref(obj_id := input_obj_id; with_new_ref := input_with_new_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DS.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DS.c#L21) · [H5DSpublic.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DSpublic.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f6ea9808700f8a0).

- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L38303)

  -------------------------------------------------------------------------- H5Dscatter() извлекает данные из предоставленной операции callback и распределяет их в предоставленный buffer `dst_buf` аналогично записи данных в dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dscatter(op := input_op; op_data := input_op_data; type_id := input_type_id; dst_space_id := input_dst_space_id; dst_buf := input_dst_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1620) · [H5Dpublic.h:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9489667bf54c8b81).

- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L45092)

  -------------------------------------------------------------------------- H5Dset_extent() устанавливает текущие размеры фрагментированного dataset `dset_id` на размеры, указанные в size.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent(dset_id := input_dset_id; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1980) · [H5Dpublic.h:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_137ce6b1ee518e4b).

- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L50047)

  ------------------------------------------------------------------------- function: H5Dset_extent_async

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; size := input_size; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2005) · [H5Dpublic.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef0d1862ff93ce6d).

### Доступ к блокам хранения

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id`, `did` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fspace_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `dapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `size`, `data_size`, `buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |
| `offset`, `filters`, `filter_mask`, `addr`, `size`, `chk_idx`, `chunk_bytes`, `nchunks` | Координаты или индекс chunk, маска применённых фильтров и его байтовый размер. Axis/extension выбирают ось и величину увеличения набора. |

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L40979)

  ------------------------------------------------------------------------- Процедура H5DOappend() расширяет dataset на количество элементов `extension` по измерению, указанному измерением `axis`, и записывает `buf` элементов в dataset. Размер `axis` основан на 0. type элемента описывается `memtype.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOappend(dset_id := input_dset_id; dxpl_id := input_dxpl_id; axis := input_axis; extension := input_extension; memtype := input_memtype; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DO.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L71) · [H5DOpublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cd74acb08dbccf5b).

- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L40541)

  ------------------------------------------------------------------------- H5DOread_chunk() считывает фрагмент необработанных данных, как указано его логическим `offset`, в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  ---------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOread_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DO.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L46) · [H5DOpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b0dacd73f1207d05).

- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L40773)

  ------------------------------------------------------------------------- H5DOwrite_chunk() записывает фрагмент необработанных данных, как указано его логическим `offset`, в фрагментированный dataset `dset_id` из buffer memory приложения `buf` в dataset в файле. Обычно данные в `buf` предварительно обрабатываются в memory с помощью специального преобразования, например сжатия. Чанк обойдет внутренний конвейер передачи данных библиотеки, включая фильтры, и будет записан непосредственно в файл.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5DOwrite_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; filters := input_filters; offset := input_offset; data_size := input_data_size; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5DO.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DO.c#L21) · [H5DOpublic.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5DOpublic.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9990ad43b017f51).

- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L40250)

  ------------------------------------------------------------------------- H5Dchunk_iter перебирает все фрагменты в dataset, вызывая предоставленный пользователем callback с подробностями фрагмента и предоставленным context `op_data.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dchunk_iter(dset_id := input_dset_id; dxpl_id := input_dxpl_id; cb := input_cb; op_data := input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2421) · [H5Dpublic.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_66864263f89ba23f).

- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L45652)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_index_type(did := input_did; idx_type := input_idx_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e888192cef6e8d64).

- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L40428)

  ---------------------------------------------------------- H5Dget_chunk_info() извлекает координаты offset, offset, mask фильтра `filter_mask`, размер `size` и адрес адреса для dataset, указанного идентификатором `dset_id`, и фрагмента, указанного index `index.`. Этот фрагмент принадлежит набору фрагментов в указанном выделении. по `fspace_id.` Если запрошенный фрагмент не существует в файле, размер будет установлен на 0 и адрес #HADDR_UNDEF. Значение, указанное filter_mask, не будет изменено. `NULL` можно передать для любых parameter `out`.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info(dset_id := input_dset_id; fspace_id := input_fspace_id; chk_idx := input_chk_idx; offset := input_offset; filter_mask := input_filter_mask; addr := input_addr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L759) · [H5Dpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f69e274a69adfa74).

- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L45024)

  ------------------------------------------------------------------------- H5Dget_chunk_info_by_coord() извлекает `filter_mask`, `size`,  и `addr` для фрагмента dataset, указанного `dset_id`, используя координаты, указанные `offset.`.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info_by_coord(dset_id := input_dset_id; offset := input_offset; filter_mask := input_filter_mask; addr := input_addr; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L691) · [H5Dpublic.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L723)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56ea129504df02b1).

- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L45065)

  ------------------------------------------------------------------------- H5Dget_chunk_storage_size() возвращает размер в byte, выделенный в файле для фрагмента необработанных данных, как указано его логическим `offset` в dataset `dset_id.`. Размер возвращается в `chunk_nbytes.`. Это размер сжатых данных, если фрагмент фильтруется, и размер может быть нулевым, если для него еще не выделено storage. dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_storage_size(dset_id := input_dset_id; offset := input_offset; chunk_bytes := input_chunk_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L632) · [H5Dpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f91c20a53d63a804).

- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L40842)

  ------------------------------------------------------------------------- H5Dget_num_chunks() извлекает количество фрагментов в наборе выбранных элементов, указанных `fspace_id`, для dataset, указанного идентификатором `dset_id.`. Если \p fspace_id равно #H5S_ALL, function получит общее количество фрагментов, сохраненных для dataset.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_num_chunks(dset_id := input_dset_id; fspace_id := input_fspace_id; nchunks := input_nchunks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L657) · [H5Dpublic.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4f86ceac6ec246b).

- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L41603)

  ---------------------------------------------------------- H5Dopen1() открывает существующий dataset для доступа в месте, указанном `loc_id.` `loc_id` , это может быть файл, группа, dataset, именованный datatype или атрибут. Если для loc_id указан атрибут, dataset или именованный datatype, то dataset будет открыт в том месте, где прикреплен атрибут, dataset или именованный datatype. name — это имя dataset, которое используется для идентификации dataset в файле.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dopen2() или макрос H5Dopen()}

  Успех: новый dataset ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen1(loc_id := input_loc_id; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Ddeprec.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L152) · [H5Dpublic.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f5b154323dc826cd).

- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L43890)

  -------------------------------------------------------------------------- H5Dopen2() открывает существующий dataset, указанный идентификатором местоположения и именем, `loc_id` и `name` соответственно.

  **Результат:** \hid_t{dataset}

  Успех: object ID dataset.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen2(loc_id := input_loc_id; name := input_name; dapl_id := input_dapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L377) · [H5Dpublic.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ab8b0176e0528d47).

- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L49792)

  ------------------------------------------------------------------------- function: H5Dopen_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dopen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; dapl_id := input_dapl_id; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L407) · [H5Dpublic.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_da7fba976bad53f7).

- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L40519)

  ------------------------------------------------------------------------- H5Dread_chunk1() считывает фрагмент необработанных данных, как указано его логическим offset `offset` в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  \deprecation_note{H5Dread_chunk2() или макрос H5Dread_chunk()}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk1(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1998) · [H5Dpublic.h:2065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L2065)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ac616c4cfeaa621).

- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L40566)

  ------------------------------------------------------------------------- H5Dread_chunk2() считывает фрагмент необработанных данных, как указано его логическим offset `offset` в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk2(dset_id := input_dset_id; dxpl_id := input_dxpl_id; offset := input_offset; filters := input_filters; buf := input_buf; buf_size := input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1328) · [H5Dpublic.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee93ff2a44ad44d6).

- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L40749)

  ------------------------------------------------------------------------- H5Dwrite_chunk() записывает фрагмент необработанных данных, как указано его логическим offset `offset`, в фрагментированный dataset `dset_id` из buffer memory приложения `buf` в dataset в файле. Обычно данные в `buf` предварительно обрабатываются в memory с помощью специального преобразования, например сжатия. Чанк обойдет внутренний конвейер передачи данных библиотеки, включая фильтры, и будет записан непосредственно в файл. С помощью этой function можно записать только один фрагмент.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_chunk(dset_id := input_dset_id; dxpl_id := input_dxpl_id; filters := input_filters; offset := input_offset; data_size := input_data_size; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1481) · [H5Dpublic.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99a557f42e75a702).

- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L53503)

  ------------------------------------------------------------------------- function: H5dont_atexit

  **Результат:** Успех: неотрицательный

  Ошибка: отрицательная, если эта function вызывается более одного раза или если она вызывается слишком поздно.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5dont_atexit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [H5.c:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L508) · [H5public.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b7ee4e2341aa02b3).

### Чтение и запись значений

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `mem_type_id`, `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `mem_space_id`, `file_space_id`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `operator_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L51393)

  ---------------------------------------------------------- H5Dfill() заполняет выделенное dataspace `space_id` в memory значением заполнения, указанным в `fill.`. Если `fill` равно NULL, используется значение заполнения 0 (ноль).

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dfill(fill := input_fill; fill_type_id := input_fill_type_id; buf := input_buf; buf_type_id := input_buf_type_id; space_id := input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1734) · [H5Dpublic.h:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_103bd66a352cb855).

- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L51706)

  -------------------------------------------------------------------------- H5Diterate() перебирает все элементы данных в buffer memory `buf`, выполняя callback op один раз для каждого такого элемента данных.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Возвращает return value последнего operator, если оно ненулевое, или ноль, если были обработаны все элементы. В противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Diterate(buf := input_buf; type_id := input_type_id; space_id := input_space_id; op := input_op; operator_data := input_operator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1785) · [H5Dpublic.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0bc5f03784190de8).

- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L40340)

  ---------------------------------------------------------- H5Dread() считывает dataset, указанный его идентификатором dset_id, из файла в buffer memory приложения \p buf. Свойства передачи данных определяются argument \p dxpl_id. datatype memory (частичного) dataset идентифицируется идентификатором `mem_type_id.`. Часть dataset для чтения определяется `mem_space_id` и \p file_space_id.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread(dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L831) · [H5Dpublic.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8fc3c00ee71a347).

- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L50366)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a9a8602fac331af).

- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L53329)

  ------------------------------------------------------------------------- H5Dread_multi() считывает данные из dataset `count`, идентификаторы которых указаны в array `dset_id`, из файла в несколько buffer memory приложения, перечисленных в array `buf`. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory каждого dataset перечислены по идентификатору в array \p mem_type_id. Части каждого dataset для чтения перечислены по идентификатору в array `file_space_id`, а части каждого buffer memory приложения для чтения перечислены по идентификатору в array mem_space_id. Все parameter array имеют длину `count.`.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi(count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L951) · [H5Dpublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_57f0eec12f5f8042).

- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L50603)

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1017)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4ed27cdac5ff92b).

- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L40401)

  ------------------------------------------------------------------------- H5Dvlen_get_buf_size() определяет количество byte, необходимое для хранения данных VL из dataset, используя \p space_id для выбора в dataset на диске и \p type_id для представления данных VL в memory. size возвращается с количеством byte, необходимых для хранения данных VL в memory.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_get_buf_size(dset_id := input_dset_id; type_id := input_type_id; space_id := input_space_id; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1430) · [H5Dpublic.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29bbc2ca4004d2cb).

- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L40360)

  -------------------------------------------------------------------------- H5Dvlen_reclaim() освобождает buffer memory, созданные для хранения datatype VL.

  **Результат:** \herr_t

  \deprecation_note{H5Treclaim()}

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_reclaim(type_id := input_type_id; space_id := input_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Ddeprec.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L293) · [H5Dpublic.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1961)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_311b16c29a2c052b).

- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L40315)

  ---------------------------------------------------------- H5Dwrite() записывает (частичный) dataset, указанный его идентификатором `dset_id`, из buffer memory приложения \p buf в файл. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory (частичного) dataset идентифицируется идентификатором `mem_type_id.`. Часть dataset для записи определяется `mem_space_id` и `file_space_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite(dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1317) · [H5Dpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90def09158f4d107).

- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L50426)

  ------------------------------------------------------------------------- function: H5Dwrite_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1366) · [H5Dpublic.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3e9487251c6ce12).

- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L53357)

  ------------------------------------------------------------------------- H5Dwrite_multi() записывает данные в dataset `count`, идентификаторы которых указаны в array `dset_id`, из нескольких buffer memory приложения, перечисленных в array `buf`. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory каждого dataset перечислены по идентификатору в array `mem_type_id`. Части каждого dataset, подлежащие записи, перечислены по идентификатору в array \p file_space_id, а части каждого buffer memory приложения, из которого осуществляется запись, перечислены по идентификатору в array `mem_space_id`. Все parameter array имеют длину `count.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi(count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1408) · [H5Dpublic.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_966b54bc358fdcf2).

- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L50891)

  ------------------------------------------------------------------------- function: H5Dwrite_multi_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; count := input_count; dset_id := input_dset_id; mem_type_id := input_mem_type_id; mem_space_id := input_mem_space_id; file_space_id := input_file_space_id; dxpl_id := input_dxpl_id; buf := input_buf; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L1438) · [H5Dpublic.h:1243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1243)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_658c26e7403a8afb).

### Создание, размерности и сведения о наборе

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dcpl_id`, `dapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `src_buf`, `dst_buf`, `size`, `dst_buf_size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L36539)

  ------------------------------------------------------------------------- function: H5Dclose

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dclose(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L451) · [H5Dpublic.h:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6febc02ca9f8a542).

- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L50951)

  ------------------------------------------------------------------------- function: H5Dclose_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L483) · [H5Dpublic.h:1750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc1bcb2841a922a5).

- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L42381)

  ------------------------------------------------------------------------- H5Dcreate1() создает dataset с именем `name` в местоположении, указанном идентификатором `loc_id.` `loc_id` , который может быть файлом, группой, dataset, именованным datatype или атрибутом. Если для `loc_id` указан атрибут, dataset или именованный datatype, то dataset будет создан в том месте, где прикреплен атрибут, dataset или именованный datatype.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dcreate2() или макрос H5Dcreate()}

  Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate1(loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; dcpl_id := input_dcpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Ddeprec.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L71) · [H5Dpublic.h:1822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a91500c86416c558).

- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L42674)

  ------------------------------------------------------------------------- H5Dcreate2() создает новый dataset с именем `name` в месте, указанном `loc_id`, и связывает постоянные и начальные постоянные свойства с этим dataset, включая datatype `dtype_id`, dataspace `space_id` и другие свойства, указанные в списке свойств создания dataset. `dcpl_id` и список свойств доступа `dapl_id` соответственно. После создания dataset открывается для доступа.

  **Результат:** \hid_t{dataset}

  Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate2(loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; lcpl_id := input_lcpl_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L152) · [H5Dpublic.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aa81feb52d639e90).

- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L37035)

  -------------------------------------------------------------------------- loc_id может указывать файл, группу, dataset, именованный datatype или атрибут. Если указан атрибут, dataset или именованный datatype, то dataset будет создан в том месте, где прикреплен атрибут, dataset или именованный datatype.

  **Результат:** Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. Перед закрытием dataset должен быть связан с иерархией групп, иначе он будет удален. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_anon(loc_id := input_loc_id; type_id := input_type_id; space_id := input_space_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L240) · [H5Dpublic.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_01dcc2738ca9c1cb).

- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L50315)

  ------------------------------------------------------------------------- function: H5Dcreate_async

  **Результат:** Успех: dataset ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; type_id := input_type_id; space_id := input_space_id; lcpl_id := input_lcpl_id; dcpl_id := input_dcpl_id; dapl_id := input_dapl_id; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L195) · [H5Dpublic.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_92fb554fc0933dda).

- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L36546)

  Внутренние процедуры API

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Ddebug(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Ddbg.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddbg.c#L52) · [H5Dpublic.h:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e61a33257dbe5454).

- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L45082)

  -------------------------------------------------------------------------- H5Dextend() проверяет, что dataset имеет размер не менее `size`, расширяя его при необходимости. Длина `size` такая же, как длина dataspace изменяемого dataset.

  **Результат:** \herr_t

  \deprecation_note{H5Dset_extent()}

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dextend(dset_id := input_dset_id; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Ddeprec.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ddeprec.c#L208) · [H5Dpublic.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08f60e28328ff5f7).

- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L36554)

  ------------------------------------------------------------------------- function: H5Dflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dflush(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2045) · [H5Dpublic.h:1594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fceb3cc9d2c7b373).

- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L36562)

  ------------------------------------------------------------------------- function: H5Dformat_convert (внутренняя)

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dformat_convert(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2124) · [H5Dpublic.h:1758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6871b91b1aa51b75).

- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L45147)

  ---------------------------------------------------------- H5Dgather() извлекает данные из выборки в предоставленном buffer src_buf и передает их предоставленной callback op в непрерывной форме.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dgather(src_space_id := input_src_space_id; src_buf := input_src_buf; type_id := input_type_id; dst_buf_size := input_dst_buf_size; dst_buf := input_dst_buf; op := input_op; op_data := input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1659) · [H5Dpublic.h:1718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_446f4fc0e25fb30e).

- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L36491)

  ------------------------------------------------------------------------- function: H5Dget_access_plist

  **Результат:** Успех: ID для копии списка свойств доступа к dataset.  Шаблон следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_access_plist(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L774) · [H5Dpublic.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_daab6f9dd632aff6).

- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L36499)

  ------------------------------------------------------------------------- function: H5Dget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания dataset.  Шаблон следует освободить, вызвав H5P_close().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_create_plist(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L733) · [H5Dpublic.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ab20eed975c4a66d).

- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L36527)

  ------------------------------------------------------------------------- function: H5Dget_offset

  **Результат:** Успех: адрес dataset.

  Ошибка: HADDR_UNDEF (также может быть допустимым return value!)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_offset(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L876) · [H5Dpublic.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_409fe26fb32392ad).

- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L36507)

  ------------------------------------------------------------------------- function: H5Dget_space

  **Результат:** Успех: ID для копии dataspace.  dataspace должно быть освобождено путем вызова H5Sclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L583) · [H5Dpublic.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_70fa8944cb0cd9da).

- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L50971)

  ------------------------------------------------------------------------- function: H5Dget_space_async

  **Результат:** Успех: ID для копии dataspace.  dataspace должно быть освобождено путем вызова H5Sclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; dset_id := input_dset_id; es_id := input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L611) · [H5Dpublic.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_95d39270edf32678).

- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L45747)

  ---------------------------------------------------------- H5Dget_space_status() определяет, выделено ли место для dataset `dset_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_status(dset_id := input_dset_id; allocation := input_allocation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5Dpublic.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L477) · [H5Dpublic.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9dd2def1f4998fc).

- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L36585)

  -------------------------------------------------------------------------- Для смежных dataset возвращаемый размер равен текущему выделенному размеру необработанных данных. Для нефильтрованных фрагментированных dataset возвращаемый размер равен количеству выделенных фрагментов, умноженному на размер фрагмента. Для отфильтрованных фрагментированных dataset возвращаемый размер — это пространство, необходимое для хранения отфильтрованных данных. Например, если используется фильтр сжатия, H5Dget_storage_size() вернет общее пространство, необходимое для хранения сжатых фрагментов.

  **Результат:** Успех: объем места для хранения, выделенного для dataset, не считая метаданных. return value может быть нулевым, если данные не были сохранены.

  Провал: ноль

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_storage_size(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L832) · [H5Dpublic.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08a1add6458fb598).

- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L36515)

  ------------------------------------------------------------------------- function: H5Dget_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Dget_type(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L692) · [H5Dpublic.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_172feab45dbe0796).

- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L36570)

  ------------------------------------------------------------------------- function: H5Drefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Drefresh(dset_id := input_dset_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [H5D.c:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5D.c#L2086) · [H5Dpublic.h:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Dpublic.h#L1618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4e926ea0b54ecc35).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
