# Наборы данных

Наборы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L40337) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L52290)

  ------------------------------------------------------------------------- Определите масштаб измерения `dsid`, который будет связан с измерением `idx` dataset `did.`

  **Результат:** \herr_t

  Успех: SUCCEED
  Ошибка: FAIL.

  Ошибка, если: Неправильные argument. Если DSID не является масштабной шкалой. Если DID является масштабной шкалой (масштабная шкала не может иметь масштабов).

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSattach_scale`](../../docs/core_catalog/bindings/document.lm2#L52290):**

  ```lm2
  document\hdf5\hdf5\H5DSattach_scale(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записи создаются в #DIMENSION_LIST и
  Атрибуты #REFERENCE_LIST, как определено в разделе `subsec_dim_scales_spec_store` документа `H5DS_UG`.

  Ошибка, если:
  - Плохие argument
  - Если `dsid` не является масштабной шкалой
  - Если `did` является масштабной шкалой (масштабная шкала не может иметь масштабов).

  -------------------------------------------------------------------------
  function: H5DSattach_scale

  Цель: Определить масштаб измерения DSID, который будет связан с размером IDX dataset DID. Записи создаются в атрибутах DIMENSION_LIST и REFERENCE_LIST.

  Примечание. Масштаб размеров `dsid` можно прикрепить к одному и тому же размеру более одного раза, что не имеет никакого эффекта.

  </details>

  **Реализация C:** [H5DS.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-133)

  Источник: [H5DS.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-115) · [H5DSpublic.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:52277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c28e43967f3e2c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L52304)

  ------------------------------------------------------------------------- Если возможно, удаляет связь масштаба измерения `dsid` с измерением `idx` dataset `did.`. При этом удаляются записи в атрибутах #DIMENSION_LIST и #REFERENCE_LIST, как определено в разделе `subsec_dim_scales_spec_store` `H5DS_UG`.

  **Результат:** \herr_t

  Успех: SUCCEED
  Ошибка: FAIL.

  Ошибка, если: Неверные argument. dataset DID или DSID не существует.
  DSID не является масштабной шкалой. DSID не прикреплен к DID.
  Обратите внимание, что масштаб может быть связан с несколькими измерениями одного и того же dataset.
  Если да, то операция отсоединения удаляет только одну из ассоциаций — DID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSdetach_scale`](../../docs/core_catalog/bindings/document.lm2#L52304):**

  ```lm2
  document\hdf5\hdf5\H5DSdetach_scale(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ошибка, если:
  - Плохие argument
  - dataset `did` или `dsid` не существует.
  - `dsid` не является масштабной шкалой.
  - `dsid` не привязан к `did`

  -------------------------------------------------------------------------
  function: H5DSdetach_scale

  Цель: если возможно, удаляет связь масштаба измерения DSID с измерением IDX dataset DID. При этом будут удалены записи в атрибутах DIMENSION_LIST и REFERENCE_LIST.

  Примечание. Масштаб может быть связан с несколькими измерениями одного и того же dataset. Если да, то операция отсоединения удаляет только одну из ассоциаций, для `did.`.

  </details>

  **Реализация C:** [H5DS.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-747)

  Источник: [H5DS.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-726) · [H5DSpublic.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-842) · [Адаптер LMX: document.lm2:52277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52277)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a1814225ac4680f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L57093)

  -------------------------------------------------------------------------- Возвращает значение #DIMENSION_LABELS для измерения `idx` dataset `did`, если оно установлено. До `size` символов имени копируются в buffer `label.`. Если метка длиннее размера, она будет обрезана до нужного размера. Размер parameter устанавливается равным размеру возвращаемого `label.`.

  **Результат:** В случае успеха указывается размер метки или ноль, если метка не найдена.
  Отрицательно в случае неудачи.

  0, если этикетка не найдена, размер этикетки, если найдена, Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSget_label`](../../docs/core_catalog/bindings/document.lm2#L57093):**

  ```lm2
  document\hdf5\hdf5\H5DSget_label(input_did input_idx input_label input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `did` не имеет метки, return value метки — NULL.

  Ошибка, если:
  - Плохие argument

  -------------------------------------------------------------------------
  function: H5DSget_label

  Цель: прочитать метку LABEL для измерения IDX dataset DID. В 'label' хранятся символы до 'size', за которыми следует признак конца string '\0'.  Если метка длиннее 'size'-1,
  , признак завершения string сохраняется в последней позиции buffer для правильного завершения string.

  </details>

  **Реализация C:** [H5DS.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1992)

  Источник: [H5DS.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1978) · [H5DSpublic.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-952) · [Адаптер LMX: document.lm2:57076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57076)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6a40b2c8be2b300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L56588)

  ------------------------------------------------------------------------- H5DSget_num_scales() определяет, сколько dimension scale прикреплено к измерению `idx` dataset `did.`

  **Результат:** Возвращает количество масштабов измерений, связанных с `did`, в случае успеха, в противном случае возвращает отрицательное значение.

  Успех: количество чешуек
  Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSget_num_scales`](../../docs/core_catalog/bindings/document.lm2#L56588):**

  ```lm2
  document\hdf5\hdf5\H5DSget_num_scales(input_did input_idx)
  ```

  <a id="worked-capi_7c70ae63a6457ee4"></a>
  **Пример на LMX · `H5DSget_num_scales`**

  Соберём входные данные для `H5DSget_num_scales` в одном описании метода.

  ```lm2
  ReadH5DSgetNumScales:
      document\hdf5\hdf5\hid_t: did
      uint: idx
      return: document\hdf5\hdf5\H5HL_DLL_int
      run:
          return: document\hdf5\hdf5\H5DSget_num_scales(did idx)
  ```

  При вызове `run` получим значение типа `H5HL_DLL_int`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5DSget_num_scales

  Цель: получить количество масштабов, связанных с измерением IDX dataset DID.

  </details>

  **Реализация C:** [H5DS.c:2375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2375)

  Источник: [H5DS.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2363) · [H5DSpublic.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:56576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7c70ae63a6457ee4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L54186)

  ------------------------------------------------------------------------- H5DSget_scale_name() извлекает атрибут имени для масштаба `did.`

  **Результат:** В случае успеха длина имени шкалы или ноль, если имя не найдено.
  Отрицательно в случае неудачи.

  размер имени, если найден, ноль, если не найден, Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSget_scale_name`](../../docs/core_catalog/bindings/document.lm2#L54186):**

  ```lm2
  document\hdf5\hdf5\H5DSget_scale_name(input_did input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В `name` возвращается до `size` символов имени шкалы; дополнительные символы, если таковые имеются, не возвращаются пользовательскому приложению.

  Если длина имени, определяющая необходимое значение размера, неизвестна, можно выполнить предварительный вызов H5DSget_scale_name(), установив для `name` значение NULL. return value этого вызова будет размер имени шкалы; это значение плюс один (1) затем можно присвоить `size` для второго вызова H5DSget_scale_name(), который получит фактическое имя.  (Значение, передаваемое с parameter `size`, должно быть на единицу больше, чем размер фактического имени в byte, чтобы можно было разместить нулевой признак-терминатор; если `size` установлен на точный размер имени, последний переданный обратно byte будет содержать нулевой знак-терминатор, и последний символ будет отсутствовать в имени, переданном обратно вызывающему приложению.)

  -------------------------------------------------------------------------
  function: H5DSget_scale_name

  Цель: Считать имя масштаба dataset DID в buffer NAME. В 'name' хранятся символы до 'size', за которыми следует признак конца string '\0'.  Если имя длиннее 'size'-1,
  , признак завершения string сохраняется в последней позиции buffer для правильного завершения string.

  </details>

  **Реализация C:** [H5DS.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2136)

  Источник: [H5DS.c:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2122) · [H5DSpublic.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-982) · [Адаптер LMX: document.lm2:54172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0fd128f704c2599a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L52321)

  -------------------------------------------------------------------------- Сообщайте, если масштаб размера `dsid` в настоящее время прикреплен к размеру `idx` dataset `did.`

  **Результат:** \htri_t

  1: И DS, и pointer dataset соответствуют 0: один из них или оба не соответствуют FAIL (-1): error

  Ошибка, если: Неверные argument. Если DSID не является масштабной шкалой. Если DID является масштабной шкалой (масштабная шкала не может иметь масштабов).

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSis_attached`](../../docs/core_catalog/bindings/document.lm2#L52321):**

  ```lm2
  document\hdf5\hdf5\H5DSis_attached(input_did input_dsid input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершается ошибкой, если:
  - Переданы неверные argument.
  - `dsid` не является dimension scale.
  - `dsid` не является dimension scale.
  - `did` является dimension scale: к самой шкале нельзя присоединять другие шкалы.

  -------------------------------------------------------------------------
  function: H5DSis_attached

  Назначение: определить, присоединена ли сейчас dimension scale DSID к измерению IDX dataset DID. Для этого проверяются pointer на DID в атрибуте REFERENCE_LIST и pointer на DSID (шкалу) в атрибуте DIMENSION_LIST.

  </details>

  **Реализация C:** [H5DS.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1242)

  Источник: [H5DS.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1223) · [H5DSpublic.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-1089) · [Адаптер LMX: document.lm2:52308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7d411276bdc6ba6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L42787)

  ------------------------------------------------------------------------- H5DSis_scale() определяет, является ли `did` масштабом измерений, т. е. имеет class = "DIMENSION_SCALE").

  **Результат:** \htri_t

  1, is, 0, нет, FAIL, ошибка

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSis_scale`](../../docs/core_catalog/bindings/document.lm2#L42787):**

  ```lm2
  document\hdf5\hdf5\H5DSis_scale(input_did)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5DSis_scale

  Цель: проверить, является ли dataset DID масштабной шкалой.

  </details>

  **Реализация C:** [H5DS.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2248)

  Источник: [H5DS.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-2238) · [H5DSpublic.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-1016) · [Адаптер LMX: document.lm2:42778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42778)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83b26a7b8da7a3c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L57116)

  ---------------------------------------------------------- H5DSiterate_scales() выполняет итерацию по масштабам, прикрепленным к измерению `dim` dataset `did.`.

  **Результат:** Возвращает return value последнего operator, если оно ненулевое, или ноль, если были обработаны все шкалы.

  **Форма вызова [`H5DSiterate_scales`](../../docs/core_catalog/bindings/document.lm2#L57116):**

  ```lm2
  document\hdf5\hdf5\H5DSiterate_scales(input_did input_dim input_idx input_visitor input_visitor_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------- H5DSiterate_scales() выполняет итерацию по масштабам, прикрепленным к измерению `dim` dataset `did.`. Для каждого масштаба в списке `visitor_data` и некоторая дополнительная информация, указанная ниже, передаются в function `visitor`. Итерация начинается с object `idx` в группе, а следующий элемент, который будет обработан operator, возвращается в `idx.`. Если `idx` равен NULL, то iterator начинается с первого member группы; поскольку в этом случае точка остановки не возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение.

  Прототип `H5DS_iterate_t`:
  это H5DS_iterate_t_snip

  Операция получает идентификатор dataset масштаба измерений `scale` и pointer на данные operator, передаваемые в H5DSiterate_scales(), `visitor_data.`

  . return value operator:

  - Ноль заставляет iterator продолжать работу, возвращая ноль, когда все member группы обработаны.
  - Положительное значение заставляет iterator немедленно возвращать это положительное значение, указывая на успех короткого замыкания.
  iterator можно перезапустить на следующем member группы.
  - Отрицательное значение заставляет iterator немедленно возвращать это значение, указывая на ошибку. iterator можно перезапустить на следующем member группы.

  H5DSiterate_scales() предполагает, что масштабы измерения, определенного `dim`, остаются неизменными в ходе итерации. Если членство изменяется во время итерации, поведение function не определено.

  -------------------------------------------------------------------------
  function: H5DSiterate_scales

  Цель: H5DSiterate_scales перебирает масштабы, прикрепленные к измерению DIM dataset DID. Для каждого масштаба в списке function посетителя передается visitor_data и некоторая дополнительная информация, указанная ниже.
  Итерация начинается с object IDX в группе, а следующий элемент, который будет обработан operator, возвращается в IDX. Если IDX равен NULL, то iterator начинается с нуля.

  parameter:

  hid_t DID;               IN: dataset
  unsigned int DIM;        IN: измерение dataset
  int *DS_IDX;             IN/OUT: на входе — index dimension scale для начала итерации,
  на выходе — следующий index для обхода. При NULL начать с первой позиции.
  H5DS_iterate_t VISITOR;  IN: visitor function
  void *VISITOR_DATA;      IN: произвольные данные для передачи в visitor function.

  Выполните итерацию по всем масштабам DIM, вызывая callback приложения с элементом, ключом и любыми данными operator.

  callback operator получает pointer на элемент,
  и pointer на данные operator, передаваемые в H5SL_iterate ('op_data').  . return value operator:
  A. Ноль заставляет iterator продолжать работу, возвращая ноль, когда все узлы этого type обработаны.
  B. Положительное значение заставляет iterator немедленно возвращать это положительное значение, указывая на успех короткого замыкания.
  C. Отрицательное значение заставляет iterator немедленно возвращать это значение, указывая на ошибку.

  -------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5DS.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1608)

  Источник: [H5DS.c:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1572) · [H5DSpublic.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-1032) · [Адаптер LMX: document.lm2:57098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57098)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a600f0464de1016).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56997)

  -------------------------------------------------------------------------- Устанавливает #DIMENSION_LABELS для измерения `idx` dataset `did.`. Если у измерения есть метка, новое значение заменяет старое.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSset_label`](../../docs/core_catalog/bindings/document.lm2#L56997):**

  ```lm2
  document\hdf5\hdf5\H5DSset_label(input_did input_idx input_label)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ошибка, если:
  - Плохие argument

  -------------------------------------------------------------------------
  function: H5DSset_label

  Цель: установить метку для измерения IDX dataset DID на значение LABEL.

  </details>

  **Реализация C:** [H5DS.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1793)

  Источник: [H5DS.c:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-1783) · [H5DSpublic.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-929) · [Адаптер LMX: document.lm2:56984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56984)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69d38e326bd7d584).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L48110)

  -------------------------------------------------------------------------- dataset `dsid` преобразуется в dataset dimension scale, как определено выше. Создает атрибут CLASS, которому присвоено значение "DIMENSION_SCALE" и пустой атрибут #REFERENCE_LIST, как описано в разделе `subsec_dim_scales_spec_store` документа `H5DS_UG`.

  **Результат:** \herr_t

  Успех: SUCCEED, Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSset_scale`](../../docs/core_catalog/bindings/document.lm2#L48110):**

  ```lm2
  document\hdf5\hdf5\H5DSset_scale(input_dsid input_dimname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если указан `dimname`, то создается атрибут NAME со значением `dimname.`.

  Ошибка, если:
  - Плохие argument
  - Если `dsid` уже является шкалой
  - Если `dsid` — это dataset, который уже имеет масштабы размеров.

  Если dataset был создан с помощью интерфейса «Таблица», «Изображение» или «Палитра» [9], не рекомендуется конвертировать его в масштаб измерений.
  (Эти dataset будут иметь таблицу, изображение или палитру CLASS.)

  что такое [9] после интерфейса палитры?

  -------------------------------------------------------------------------
  function: H5DSset_scale

  Цель: dataset DSID преобразуется в dataset dimension scale.
  Создает атрибут CLASS, которому присвоено значение "DIMENSION_SCALE" и пустой атрибут REFERENCE_LIST.
  Если указан DIMNAME, создается атрибут NAME со значением DIMNAME.

  </details>

  **Реализация C:** [H5DS.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-72)

  Источник: [H5DS.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-58) · [H5DSpublic.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-873) · [Адаптер LMX: document.lm2:48098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48098)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2c1c0d2767e2189c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L55003)

  ---------------------------------------------------------- H5DSwith_new_ref() принимает любой идентификатор object и проверяет, используются ли новые ссылки для масштабов измерений. В настоящее время новые ссылки используются, когда терминальный разъем object VOL не является собственным (сквозной разъем, установленный поверх собственного разъема, все еще имеет собственный терминальный разъем и поэтому не учитывается), или когда H5_DIMENSION_SCALES_WITH_NEW_REF настроен с помощью параметра конфигурации.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5DSwith_new_ref`](../../docs/core_catalog/bindings/document.lm2#L55003):**

  ```lm2
  document\hdf5\hdf5\H5DSwith_new_ref(input_obj_id input_with_new_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5DSwith_new_ref

  Цель: определяет, используются ли новые привязки с масштабами размеров.
  function H5DSwith_new_ref принимает любой идентификатор object и проверяет, используются ли новые ссылки для масштабов размеров. В настоящее время новые ссылки используются, когда терминальный разъем object VOL не является собственным (обратите внимание, что сквозной разъем, установленный поверх собственного разъема, все еще имеет собственный терминальный разъем и поэтому не учитывается), или когда H5_DIMENSION_SCALES_WITH_NEW_REF настроен с помощью параметра конфигурации.

  </details>

  **Реализация C:** [H5DS.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-38)

  Источник: [H5DS.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DS.c&lang=ru#line-21) · [H5DSpublic.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DSpublic.h&lang=ru#line-789) · [Адаптер LMX: document.lm2:54991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9f6ea9808700f8a0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L44384)

  -------------------------------------------------------------------------- H5Dscatter() извлекает данные из предоставленной операции callback и распределяет их в предоставленный buffer `dst_buf` аналогично записи данных в dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Dscatter`](../../docs/core_catalog/bindings/document.lm2#L44384):**

  ```lm2
  document\hdf5\hdf5\H5Dscatter(input_op input_op_data input_type_id input_dst_space_id input_dst_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dst_space_id — это dataspace, которое определяет размер \p dst_buf и выбор внутри него для распределения данных.

  type_id — это datatype, которые должны быть распределены как по исходному, так и по целевому buffer.

  Размер dst_buf должен быть как минимум равен числу элементов в экстенте `dst_space_id`, умноженному на размер в byte type_id.

  Чтобы получить данные, подлежащие распределению, H5Dscatter() неоднократно вызывает `op`, который должен возвращать допустимый исходный buffer, пока не будет получено достаточно данных для заполнения выборки.

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1547)

  Источник: [H5Dpublic.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1620) · [Адаптер LMX: document.lm2:44367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44367) · [H5Dpublic.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1656) · [Адаптер LMX: document.lm2:44367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9489667bf54c8b81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L51590)

  -------------------------------------------------------------------------- H5Dset_extent() устанавливает текущие размеры фрагментированного dataset `dset_id` на размеры, указанные в size.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dset_extent`](../../docs/core_catalog/bindings/document.lm2#L51590):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent(input_dset_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  size — это размерный array 1 с n элементами, где `n` — это ранг текущего dataspace dataset.

  Эту function можно применить к следующим dataset:
  - Фрагментированный dataset с неограниченными размерами.
  - Фрагментированный dataset с фиксированными размерами, если новые размеры измерений меньше максимальных размеров, установленных с помощью maxdims (см. H5Screate_simple()).
  - Внешний dataset с неограниченными размерами.
  - Внешний dataset с фиксированными размерами, если новые размеры размеров меньше максимальных размеров, установленных с помощью `maxdims`.

  Обратите внимание, что внешние dataset всегда смежны и могут расширяться только по первому измерению.

  Пространство на диске немедленно выделяется для нового экстента dataset, если для времени выделения пространства dataset установлено значение #H5D_ALLOC_TIME_EARLY.

  Значения заполнения будут записаны в dataset в любой из следующих ситуаций, но не иначе:

  - Если для времени заполнения dataset установлено значение #H5D_FILL_TIME_IFSET и определено значение заполнения (см. H5Pset_fill_time() и H5Pset_fill_value()).
  - Если время заполнения dataset установлено на #H5D_FILL_TIME_ALLOC (см. H5Pset_alloc_time())

  -------------------------------------------------------------------------
  function: H5Dset_extent

  Цель: Изменяет размеры dataset.
  Можно изменить на меньший размер.

  Примечание. Если размеры, указанные в array `size`, меньше текущих размеров измерений dataset, H5Dset_extent() уменьшит размеры измерений dataset до указанных значений. Пользовательское приложение несет ответственность за то, чтобы ценные данные не были потеряны, поскольку H5Dset_extent() не проверяет.

  Примечание. За исключением внешних dataset, H5Dset_extent() предназначен только для фрагментированных dataset, а не для смежных dataset.

  Примечание. Вызов H5Dset_extent() влияет на dataspace dataset.  Если handle dataspace был открыт для dataset до вызова H5Dset_extent(), то этот handle dataspace больше не будет отражать правильный размер dataspace dataset. H5Dget_space() должен быть вызван (после закрытия предыдущего handle), чтобы получить текущий экстент dataspace.

  с: 1.8.0

  </details>

  **Реализация C:** [H5D.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1991)

  Источник: [H5D.c:1980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1980) · [H5Dpublic.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1496) · [Адаптер LMX: document.lm2:51568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51568)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_137ce6b1ee518e4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L45700)

  ------------------------------------------------------------------------- function: H5Dset_extent_async

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dset_extent_async`](../../docs/core_catalog/bindings/document.lm2#L45700):**

  ```lm2
  document\hdf5\hdf5\H5Dset_extent_async(input_app_file input_app_func input_app_line input_dset_id input_size input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Dset_extent.

  </details>

  **Реализация C:** [H5D.c:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2015)

  Источник: [H5D.c:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2005) · [H5Dpublic.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1565) · [Адаптер LMX: document.lm2:45680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45680)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef0d1862ff93ce6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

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

- [`document\hdf5\H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L52392)

  ------------------------------------------------------------------------- Процедура H5DOappend() расширяет dataset на количество элементов `extension` по измерению, указанному измерением `axis`, и записывает `buf` элементов в dataset. Размер `axis` основан на 0. type элемента описывается `memtype.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5DOappend`](../../docs/core_catalog/bindings/document.lm2#L52392):**

  ```lm2
  document\hdf5\hdf5\H5DOappend(input_dset_id input_dxpl_id input_axis input_extension input_memtype input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта процедура объединяет вызовы H5Dset_extent(),
  H5Sselect_hyperslab(),  и H5Dwrite() в одну процедуру, которая упрощает разработку приложений для обычного случая добавления элементов в существующий dataset.

  Для многомерного dataset добавление к одному измерению приведет к созданию смежной гиперплиты поверх других измерений.
  Например, если dataset 3-D имеет размеры измерений (3, 5, 8),
  , расширение 0-го измерения (в настоящее время размера 3) с помощью 3 добавит элементы 3*5*8 = 120  (на которые должен указывать parameter buffer) к dataset, создавая окончательные размеры измерений. (6, 5, 8).

  Если dataset имеет более одного неограниченного измерения, к любому из этих измерений можно добавить, но только по одному измерению за один вызов H5DOappend().

  -------------------------------------------------------------------------
  function: H5DOappend()

  Цель: добавить элементы в dataset.

  с: 1.10.0

  </details>

  **Реализация C:** [H5DO.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-86)

  Источник: [H5DO.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-71) · [H5DOpublic.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:52373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cd74acb08dbccf5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L52152)

  ------------------------------------------------------------------------- H5DOread_chunk() считывает фрагмент необработанных данных, как указано его логическим `offset`, в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  ---------------------------------------------------------------------------

  **Форма вызова [`H5DOread_chunk`](../../docs/core_catalog/bindings/document.lm2#L52152):**

  ```lm2
  document\hdf5\hdf5\H5DOread_chunk(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dxpl_id — идентификатор списка свойств передачи данных.

  mask `filters` указывает, какие фильтры используются с чанками при записи. Нулевое значение указывает, что к чану применяются все включенные фильтры. Фильтр пропускается, если включен bit, соответствующий положению фильтра в конвейере (<tt>0 < позиция < 32</tt>) ).

  offset — это array, определяющий логическую позицию первого элемента фрагмента в dataspace dataset. Длина array offset должна равняться числу измерений или рангу dataspace. Значения в `offset` не должны превышать пределы размеров и должны указывать точку, которая попадает на границу фрагмента dataset.

  buf — это buffer memory, содержащий фрагмент, прочитанный из dataset в файле.

  Пример Следующий код иллюстрирует использование H5DOread_chunk() для чтения фрагмента dataset:
  H5DO_examples.c H5DOread

  1.10.3  function устарела в пользу H5Dread_chunk.

  -------------------------------------------------------------------------
  function: H5DOread_chunk

  Цель: Считывает весь фрагмент файла напрямую.

  Вызов H5DOread_chunk() был перенесен в H5Dread_chunk. Эта простая оболочка остается, чтобы люди могли ссылаться на библиотеку высокого уровня, не меняя свой код.

  устарела: эта function была признана устаревшей в пользу function H5Dread_chunk() начиная с HDF5-1.10.3.
  . В HDF5 1.10.3,  функциональность H5DOread_chunk() была перенесена в H5Dread_chunk().
  устарело: для совместимости этот вызов API оставлен как заглушка, которая просто вызывает H5Dread_chunk().  Новый код должен использовать H5Dread_chunk().

  с: 1.10.2, 1.8.19

  </details>

  **Реализация C:** [H5DO.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-60)

  Источник: [H5DO.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-46) · [H5DOpublic.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:52135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52135)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b0dacd73f1207d05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52345)

  ------------------------------------------------------------------------- H5DOwrite_chunk() записывает фрагмент необработанных данных, как указано его логическим `offset`, в фрагментированный dataset `dset_id` из buffer memory приложения `buf` в dataset в файле. Обычно данные в `buf` предварительно обрабатываются в memory с помощью специального преобразования, например сжатия. Чанк обойдет внутренний конвейер передачи данных библиотеки, включая фильтры, и будет записан непосредственно в файл.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5DOwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52345):**

  ```lm2
  document\hdf5\hdf5\H5DOwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dxpl_id — идентификатор списка свойств передачи данных.

  фильтры — это mask, предоставляющая запись о том, какие фильтры используются с фрагментом. Значение mask по умолчанию равно нулю (`0`), что указывает на то, что применяются все включенные фильтры. Фильтр пропускается, если включен bit, соответствующий положению фильтра в конвейере (<tt>0 ≤ позиция < 32</tt>) ). Эта mask сохраняется вместе с чанком в файле.

  offset — это array, определяющий логическую позицию первого элемента фрагмента в dataspace dataset. Длина array offset должна равняться количеству измерений или рангу dataspace. Значения в `offset` не должны превышать пределы размеров и должны указывать точку, которая попадает на границу фрагмента dataset.

  data_size — это размер фрагмента в byte, представляющий количество byte, которые необходимо прочитать из buffer. `buf.` Если фрагмент данных был предварительно сжат, `data_size` должен соответствовать размеру сжатых данных.

  buf — это buffer memory, содержащий данные, которые будут записаны в фрагмент файла.
  Он должен кодировать весь фрагмент, включая любые элементы частичного краевого фрагмента, находящиеся за пределами dataspace; подробности см. в H5Dwrite_chunk().

  Пример Следующий код иллюстрирует использование H5DOwrite_chunk для записи всего dataset, фрагмент за фрагментом:
  H5DO_examples.c H5DOwrite

  1.10.3  function устарела в пользу H5Dwrite_chunk.

  -------------------------------------------------------------------------
  function: H5DOwrite_chunk

  Цель: Записывает весь фрагмент непосредственно в файл.

  Вызов H5DOwrite_chunk() был перенесен в H5Dwrite_chunk. Эта простая оболочка остается, чтобы люди могли ссылаться на библиотеку высокого уровня, не меняя свой код.

  устарела: эта function была признана устаревшей в пользу function H5Dwrite_chunk() из HDF5-1.10.3.
  . Функциональность H5DOwrite_chunk() была перенесена в H5Dwrite_chunk().
  устарело: для совместимости этот вызов API оставлен как заглушка, которая просто вызывает H5Dwrite_chunk(). Новый код должен использовать H5Dwrite_chunk().

  внимание: соблюдайте осторожность при использовании H5DOread_chunk() и H5DOwrite_chunk(), поскольку они читают и записывают фрагменты данных непосредственно в файл.
  H5DOwrite_chunk() обходит выбор гиперслоя, преобразование данных из одного datatype в другой и конвейер фильтрации для записи фрагмента.
  Прежде чем использовать эту function, разработчики должны иметь опыт работы с этими процессами. Дополнительную информацию см. в `H5DO_UG`.

  примечание: H5DOread_chunk() и H5DOwrite_chunk() не поддерживаются в параллельном режиме и не поддерживают type переменной длины.

  с: 1.8.11

  </details>

  **Реализация C:** [H5DO.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-35)

  Источник: [H5DO.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DO.c&lang=ru#line-21) · [H5DOpublic.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5DOpublic.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:52326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52326)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9990ad43b017f51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L51709)

  ------------------------------------------------------------------------- H5Dchunk_iter перебирает все фрагменты в dataset, вызывая предоставленный пользователем callback с подробностями фрагмента и предоставленным context `op_data.`

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dchunk_iter`](../../docs/core_catalog/bindings/document.lm2#L51709):**

  ```lm2
  document\hdf5\hdf5\H5Dchunk_iter(input_dset_id input_dxpl_id input_cb input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример. Для каждого фрагмента выведите выделенный размер фрагмента (0 для нераспределенных фрагментов).
  H5D_examples.c H5Dchunk_iter_cb Перебрать все фрагментированные dataset и фрагменты в файле.
  H5D_examples.c H5Ovisit_cb

  \callback_note

  -------------------------------------------------------------------------
  function: H5Dchunk_iter

  Цель: перебирает все фрагменты dataset с заданным callback и пользовательскими данными.

  parameter:
  hid_t dset_id;          IN: Чанкированный dataset ID
  hid_t dxpl_id;          IN: Список свойств передачи dataset ID
  H5D_chunk_iter_op_t cb IN: callback пользователя, вызываемая для каждого фрагмента.
  void *op_data           IN/OUT: Необязательные пользовательские данные, передаваемые в callback пользователя.

  Примечание. До версии HDF5 1.14.4,  адрес, передаваемый callback, не учитывал блокировку пользователя.

  с: 1.14.0

  </details>

  **Реализация C:** [H5D.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2437)

  Источник: [H5D.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2421) · [H5Dpublic.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-726) · [Адаптер LMX: document.lm2:51694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_66864263f89ba23f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L53221)

  **Форма вызова [`H5Dget_chunk_index_type`](../../docs/core_catalog/bindings/document.lm2#L53221):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_index_type(input_did input_idx_type)
  ```

  **Реализация C:** [H5D.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2177)

  Источник: [H5Dpublic.h:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1759) · [Адаптер LMX: document.lm2:53214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e888192cef6e8d64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L52065)

  ---------------------------------------------------------- H5Dget_chunk_info() извлекает координаты offset, offset, mask фильтра `filter_mask`, размер `size` и адрес адреса для dataset, указанного идентификатором `dset_id`, и фрагмента, указанного index `index.`. Этот фрагмент принадлежит набору фрагментов в указанном выделении. по `fspace_id.` Если запрошенный фрагмент не существует в файле, размер будет установлен на 0 и адрес #HADDR_UNDEF. Значение, указанное filter_mask, не будет изменено. `NULL` можно передать для любых parameter `out`.

  **Результат:** \herr_t

  **Форма вызова [`H5Dget_chunk_info`](../../docs/core_catalog/bindings/document.lm2#L52065):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info(input_dset_id input_fspace_id input_chk_idx input_offset input_filter_mask input_addr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  chk_idx — это index фрагмента в выборке. Значение index может иметь значение 0 вплоть до количества фрагментов, хранящихся в файле, который имеет непустое пересечение с выбранным dataspace файла.

  fspace_id определяет выбор dataspace файла.  Предполагается, что #H5S_ALL будет указывать текущий выбор.

  Примечание. До версии HDF5 1.14.4,  сообщаемый адрес не учитывал блокировку пользователя.

  примечание: начиная с 1.10.5,  пересечение dataspace еще не поддерживается. Следовательно, index включает все записанные фрагменты.

  примечание: имейте в виду, что эта function в настоящее время не поддерживает нетривиальные выборки; таким образом, `fspace_id` не имеет никакого эффекта. Кроме того, реализация неправильно обрабатывает макрос #H5S_ALL.  В качестве обходного пути приложение может получить dataspace для dataset с помощью H5Dget_space() и передать его в `fspace_id.`. Это будет исправлено в будущем выпуске.

  с: 1.10.5

  </details>

  **Реализация C:** [H5D.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2317)

  Источник: [H5Dpublic.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-759) · [Адаптер LMX: document.lm2:52044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52044) · [H5Dpublic.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:52044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f69e274a69adfa74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L54504)

  ------------------------------------------------------------------------- H5Dget_chunk_info_by_coord() извлекает `filter_mask`, `size`,  и `addr` для фрагмента dataset, указанного `dset_id`, используя координаты, указанные `offset.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Dget_chunk_info_by_coord`](../../docs/core_catalog/bindings/document.lm2#L54504):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_info_by_coord(input_dset_id input_offset input_filter_mask input_addr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрошенный фрагмент не существует в файле, для `size` будет установлено значение от 0, `addr`  до `HADDR_UNDEF`, а buffer \p filter_mask не будет изменен.

  offset — это pointer на одномерный array размером, равным рангу dataset. Каждый элемент представляет собой логическую позицию первого элемента фрагмента в измерении.

  Примечание. До версии HDF5 1.14.4,  сообщаемый адрес не учитывал блокировку пользователя.

  с: 1.10.5

  </details>

  **Реализация C:** [H5D.c:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2386)

  Источник: [H5Dpublic.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54487) · [H5Dpublic.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:54487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56ea129504df02b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L54482)

  ------------------------------------------------------------------------- H5Dget_chunk_storage_size() возвращает размер в byte, выделенный в файле для фрагмента необработанных данных, как указано его логическим `offset` в dataset `dset_id.`. Размер возвращается в `chunk_nbytes.`. Это размер сжатых данных, если фрагмент фильтруется, и размер может быть нулевым, если для него еще не выделено storage. dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Dget_chunk_storage_size`](../../docs/core_catalog/bindings/document.lm2#L54482):**

  ```lm2
  document\hdf5\hdf5\H5Dget_chunk_storage_size(input_dset_id input_offset input_chunk_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2218)

  Источник: [H5Dpublic.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:54469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54469) · [H5Dpublic.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:54469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54469)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f91c20a53d63a804).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L52215)

  ------------------------------------------------------------------------- H5Dget_num_chunks() извлекает количество фрагментов в наборе выбранных элементов, указанных `fspace_id`, для dataset, указанного идентификатором `dset_id.`. Если \p fspace_id равно #H5S_ALL, function получит общее количество фрагментов, сохраненных для dataset.

  **Результат:** \herr_t

  **Форма вызова [`H5Dget_num_chunks`](../../docs/core_catalog/bindings/document.lm2#L52215):**

  ```lm2
  document\hdf5\hdf5\H5Dget_num_chunks(input_dset_id input_fspace_id input_nchunks)
  ```

  <a id="worked-capi_b4f86ceac6ec246b"></a>
  **Пример на LMX · `H5Dget_num_chunks`**

  Проверим ответ HDF5 после `H5Dget_num_chunks`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Dget_num_chunks(dset_id fspace_id nchunks)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  fspace_id определяет выбор dataspace файла.  Предполагается, что #H5S_ALL будет использоваться для указания текущего выбора.

  Примечание. Имейте в виду, что эта function в настоящее время не поддерживает нетривиальные выборы, поэтому `fspace_id` не имеет никакого эффекта. Кроме того, реализация неправильно обрабатывает макрос #H5S_ALL.  В качестве обходного пути приложение может получить dataspace для dataset с помощью H5Dget_space() и передать его в `fspace_id.`. Это будет исправлено в будущем выпуске.

  с: 1.10.5

  </details>

  **Реализация C:** [H5D.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2268)

  Источник: [H5Dpublic.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:52202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52202) · [H5Dpublic.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-689) · [Адаптер LMX: document.lm2:52202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4f86ceac6ec246b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L48202)

  ---------------------------------------------------------- H5Dopen1() открывает существующий dataset для доступа в месте, указанном `loc_id.` `loc_id` , это может быть файл, группа, dataset, именованный datatype или атрибут. Если для loc_id указан атрибут, dataset или именованный datatype, то dataset будет открыт в том месте, где прикреплен атрибут, dataset или именованный datatype. name — это имя dataset, которое используется для идентификации dataset в файле.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dopen2() или макрос H5Dopen()}

  Успех: новый dataset ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dopen1`](../../docs/core_catalog/bindings/document.lm2#L48202):**

  ```lm2
  document\hdf5\hdf5\H5Dopen1(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dataset, открытый с помощью этой function, должен быть закрыт с помощью H5Dclose(), когда dataset больше не нужен, чтобы не возникло утечек ресурсов.

  1.8.0 function H5Dopen() переименована в H5Dopen1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Dopen1

  Цель: находит dataset с именем NAME по адресу LOC_ID, открывает его и возвращает ID. dataset должен быть закрыт, когда вызывающий объект больше не заинтересован в нем.

  Примечание. Устарело в пользу H5Dopen2.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Ddeprec.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-167)

  Источник: [H5Ddeprec.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-152) · [H5Dpublic.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1891) · [Адаптер LMX: document.lm2:48177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f5b154323dc826cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L50066)

  -------------------------------------------------------------------------- H5Dopen2() открывает существующий dataset, указанный идентификатором местоположения и именем, `loc_id` и `name` соответственно.

  **Результат:** \hid_t{dataset}

  Успех: object ID dataset.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dopen2`](../../docs/core_catalog/bindings/document.lm2#L50066):**

  ```lm2
  document\hdf5\hdf5\H5Dopen2(input_loc_id input_name input_dapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id может указывать файл, группу, dataset, именованный datatype или атрибут.  Если указан атрибут, dataset или именованный datatype, то dataset будет открыт в том месте, где прикреплен атрибут, dataset или именованный datatype.

  -------------------------------------------------------------------------
  function: H5Dopen2

  Цель: находит dataset с именем NAME по адресу LOC_ID, открывает его и возвращает ID. dataset должен быть закрыт, когда вызывающий объект больше не заинтересован в нем.

  Принимает список свойств доступа к dataset.

  начиная с: 1.8.0

  см.: H5Dcreate2(), H5Dclose()

  </details>

  **Реализация C:** [H5D.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-393)

  Источник: [H5D.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-377) · [H5Dpublic.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:50052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50052)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ab8b0176e0528d47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L45392)

  ------------------------------------------------------------------------- function: H5Dopen_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dopen_async`](../../docs/core_catalog/bindings/document.lm2#L45392):**

  ```lm2
  document\hdf5\hdf5\H5Dopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_dapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Dopen2.

  </details>

  **Реализация C:** [H5D.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-418)

  Источник: [H5D.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-407) · [H5Dpublic.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:45370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_da7fba976bad53f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L52173)

  ------------------------------------------------------------------------- H5Dread_chunk1() считывает фрагмент необработанных данных, как указано его логическим offset `offset` в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  \deprecation_note{H5Dread_chunk2() или макрос H5Dread_chunk()}

  **Форма вызова [`H5Dread_chunk1`](../../docs/core_catalog/bindings/document.lm2#L52173):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk1(input_dset_id input_dxpl_id input_offset input_filters input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  offset — это array, определяющий логическую позицию первого элемента фрагмента в dataspace dataset. Длина array `offset` должна равняться числу измерений или рангу dataspace. Значения в `offset` не должны превышать пределы размеров и должны указывать точку, которая попадает на границу фрагмента dataset.

  mask `filters` указывает, какие фильтры использовались при записи чанка. Нулевое значение (все bit 0) указывает, что к фрагменту применяются все включенные фильтры. Фильтр пропускается, если включен bit, соответствующий положению фильтра в конвейере (0 ≤ позиция < 32).

  buf — это buffer memory, содержащий фрагмент, прочитанный из dataset в файле.

  subsec_hldo_direct_chunk_using для получения дополнительной информации.

  2.0.0 function устарела.

  внимание: настоятельно рекомендуется использовать H5Dread_chunk2() вместо этой function из-за возможности повреждения memory. При типичном использовании этой function приложение не имеет возможности узнать размер фрагмента на диске или даже максимальный размер (фильтры могут увеличить размер фрагмента). Библиотека также не имеет возможности узнать размер `buf`, поэтому существует вероятность того, что библиотека сможет записать данные за пределы buffer. Единственный общий способ избежать этой проблемы, помимо обновления до H5Dread_chunk2(), — это заранее запросить размер фрагмента, что может быть дорогостоящим.

  внимание: соблюдайте осторожность при использовании H5Dread_chunk1() и H5Dwrite_chunk(), поскольку они читают и записывают фрагменты данных непосредственно в файл. H5Dwrite_chunk() обходит выбор гиперслоя, преобразование данных из одного datatype в другой и конвейер фильтрации для записи фрагмента. Прежде чем использовать эту function, разработчики должны иметь опыт работы с этими процессами. Пожалуйста, посмотрите
  примечание: H5Dread_chunk1() и H5Dwrite_chunk() в настоящее время не поддерживаются параллельным HDF5 и не поддерживают datatype переменной длины.

  с: 1.10.2

  </details>

  **Реализация C:** [H5Ddeprec.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-352)

  Источник: [H5Dpublic.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1998) · [Адаптер LMX: document.lm2:52156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52156) · [H5Dpublic.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-2065) · [Адаптер LMX: document.lm2:52156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ac616c4cfeaa621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L52197)

  ------------------------------------------------------------------------- H5Dread_chunk2() считывает фрагмент необработанных данных, как указано его логическим offset `offset` в фрагментированном dataset `dset_id` из dataset в файле в buffer memory приложения `buf.` Данные в `buf` считываются непосредственно из файла, минуя внутренние данные библиотеки. перекачивающий трубопровод, включая фильтры.

  **Результат:** \herr_t

  **Форма вызова [`H5Dread_chunk2`](../../docs/core_catalog/bindings/document.lm2#L52197):**

  ```lm2
  document\hdf5\hdf5\H5Dread_chunk2(input_dset_id input_dxpl_id input_offset input_filters input_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  offset — это array, определяющий логическую позицию первого элемента фрагмента в dataspace dataset. Длина array `offset` должна равняться количеству измерений или рангу dataspace. Значения в `offset` не должны превышать пределы размеров и должны указывать точку, которая попадает на границу фрагмента dataset.

  mask `filters` указывает, какие фильтры использовались при записи чанка. Нулевое значение (все bit 0) указывает, что к фрагменту применяются все включенные фильтры. Фильтр пропускается, если включен bit, соответствующий положению фильтра в конвейере (0 ≤ позиция < 32).

  buf — это buffer memory, содержащий фрагмент, прочитанный из dataset в файле.

  buf_size должен быть передан как pointer на переменную, содержащую выделенный размер (в byte) buffer memory. `buf.` При выходе
  *buf_size установлен на размер buffer, необходимый для чтения фрагмента, который совпадает с размером фрагмента на диске. Если значение
  Переданного *buf_size недостаточно для чтения всего фрагмента, данные не считываются. `buf` может быть передан как NULL, если `*buf_size` равен 0. `filters` , который всегда устанавливается этой function, даже если чанк не был прочитан.

  subsec_hldo_direct_chunk_using для получения дополнительной информации.

  внимание: соблюдайте осторожность при использовании H5Dread_chunk2() и H5Dwrite_chunk(), поскольку они читают и записывают фрагменты данных непосредственно в файл. H5Dwrite_chunk() обходит выбор гиперслоя, преобразование данных из одного datatype в другой и конвейер фильтрации для записи фрагмента. Прежде чем использовать эту function, разработчики должны иметь опыт работы с этими процессами. Пожалуйста, посмотрите
  примечание: H5Dread_chunk2() и H5Dwrite_chunk() в настоящее время не поддерживаются параллельным HDF5 и не поддерживают datatype переменной длины.

  с: 2.0.0

  </details>

  **Реализация C:** [H5D.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1181)

  Источник: [H5Dpublic.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1328) · [Адаптер LMX: document.lm2:52178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52178) · [H5Dpublic.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1391) · [Адаптер LMX: document.lm2:52178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52178)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee93ff2a44ad44d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52368)

  ------------------------------------------------------------------------- H5Dwrite_chunk() записывает фрагмент необработанных данных, как указано его логическим offset `offset`, в фрагментированный dataset `dset_id` из buffer memory приложения `buf` в dataset в файле. Обычно данные в `buf` предварительно обрабатываются в memory с помощью специального преобразования, например сжатия. Чанк обойдет внутренний конвейер передачи данных библиотеки, включая фильтры, и будет записан непосредственно в файл. С помощью этой function можно записать только один фрагмент.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dwrite_chunk`](../../docs/core_catalog/bindings/document.lm2#L52368):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_chunk(input_dset_id input_dxpl_id input_filters input_offset input_data_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  фильтры — это mask, предоставляющая запись о том, какие фильтры используются с фрагментом. Значение mask по умолчанию равно нулю (0), что указывает на то, что применяются все включенные фильтры. Фильтр пропускается, если включен bit, соответствующий положению фильтра в конвейере (0 ≤ позиция < 32).
  Эта mask сохраняется вместе с чанком в файле.

  offset — это array, определяющий логическую позицию первого элемента фрагмента в dataspace dataset.
  длина array offset должна равняться числу измерений или рангу dataspace. Значения offset не должны превышать пределы размеров и должны указывать точку, которая попадает на границу фрагмента dataset.

  data_size — это размер фрагмента в byte, представляющий количество byte, которые необходимо прочитать из buffer. `buf.` Если фрагмент данных был предварительно сжат, `data_size` должен соответствовать размеру сжатых данных.

  buf — buffer memory, содержащий данные для записи.
  фрагмент в файле.

  Данные в `buf` должны кодировать целый фрагмент. Перед фильтрацией чанк всегда содержит каждый элемент, охватываемый размерами чанка, поэтому его размер в byte является произведением размеров чанка и размера datatype. Это также верно для частичных краевых фрагментов, которые выходят за пределы текущего экстента dataspace: элементы вне dataspace все еще должны присутствовать, и обычно им присваивается значение заполнения.

  Если нет фильтров
  применяются к чану, `data_size` должен равняться полному размеру чанка. Если применяются фильтры, их изменение на `buf` должно привести к получению точно полного размера фрагмента. Чанк, который кодирует только элементы внутри dataspace, не является допустимым чанком.

  H5Dwrite_chunk() не проверяет содержимое `buf`, поэтому ответственность за соблюдение этих требований несет вызывающий объект.

  -------------------------------------------------------------------------
  function: H5Dwrite_chunk

  Цель: Записывает весь фрагмент непосредственно в файл.

  внимание: соблюдайте осторожность при использовании H5Dread_chunk2() и H5Dwrite_chunk(), поскольку они читают и записывают фрагменты данных непосредственно в файл. H5Dwrite_chunk() обходит выбор гиперслоя, преобразование данных из одного datatype в другой и конвейер фильтрации для записи фрагмента. Прежде чем использовать эту function, разработчики должны иметь опыт работы с этими процессами.

  примечание: H5Dread_chunk2() и H5Dwrite_chunk() в настоящее время не поддерживаются параллельным HDF5 и не поддерживают type переменной длины.

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1491)

  Источник: [H5D.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1481) · [H5Dpublic.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:52349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52349)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99a557f42e75a702).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L59479)

  ------------------------------------------------------------------------- function: H5dont_atexit

  **Результат:** Успех: неотрицательный

  Ошибка: отрицательная, если эта function вызывается более одного раза или если она вызывается слишком поздно.

  -------------------------------------------------------------------------

  **Форма вызова [`H5dont_atexit`](../../docs/core_catalog/bindings/document.lm2#L59479):**

  ```lm2
  document\hdf5\hdf5\H5dont_atexit()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: указывает, что библиотека не должна выполнять очистку после себя, когда приложение завершает работу путем вызова метода выхода() или возврата из function main().  Эту function необходимо вызывать перед использованием любой другой function или константы HDF5, иначе она не будет иметь никакого эффекта.

  Если используется эта function, то определенные buffer memory не будут освобождены, а открытые файлы не будут очищены автоматически.
  Приложение по-прежнему может явно вызывать H5close() для выполнения этих задач.

  </details>

  **Реализация C:** [H5.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-529)

  Источник: [H5.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-508) · [H5public.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-582) · [Адаптер LMX: document.lm2:59455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b7ee4e2341aa02b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Чтение и запись значений

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `mem_type_id`, `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `mem_space_id`, `file_space_id`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `operator_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `buf`, `fill`, `fill_type_id`, `buf_type_id`, `size` | Данные чтения/записи или значение заполнения с отдельными типами. Read заполняет назначение, write получает источник; размеры буфера и объём элемента учитываются отдельно. |

- [`document\hdf5\H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L46625)

  ---------------------------------------------------------- H5Dfill() заполняет выделенное dataspace `space_id` в memory значением заполнения, указанным в `fill.`. Если `fill` равно NULL, используется значение заполнения 0 (ноль).

  **Результат:** \herr_t

  **Форма вызова [`H5Dfill`](../../docs/core_catalog/bindings/document.lm2#L46625):**

  ```lm2
  document\hdf5\hdf5\H5Dfill(input_fill input_fill_type_id input_buf input_buf_type_id input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  fill_type_id указывает datatype значения заполнения.
  buf указывает buffer, в который будут записываться элементы заполнения. `buf_type_id` указывает datatype этих элементов данных.

  ------------------------------------------------------------------------- Имя Цель H5Dfill Заполнить выделенную область в memory значением Использование
  herr_t H5Dfill(fill, fill_type, space, buf, buf_type) const void *fill;       IN: pointer на значение заполнения для использования hid_t fill_type_id;     IN: Datatype значения заполнения.
  void *buf;              IN/OUT: buffer memory для заполнения выделения внутри hid_t buf_type_id;      IN: Datatype элементов в buffer hid_t space_id;         IN: dataspace, описывающее buffer memory и содержащее выделение для использования.

  Результат Неотрицательный в случае успеха и отрицательный в случае неудачи.
  описание Используйте выделение в dataspace для заполнения элементов в buffer memory. Глобальные переменные
  комментарии, ошибки, предположения Если parameter "fill" равен NULL, в качестве примеров заполнения используйте все нули. Версия история изменений
  --------------------------------------------------------------------------

  Примечание. Обратите внимание: если datatype значения заполнения отличается от datatype buffer memory, значение заполнения будет преобразовано в datatype buffer memory перед заполнением выделения.

  Примечание. Иногда приложения записывают данные только в части выделенного dataset. В таких случаях часто бывает полезно заполнить неиспользуемое пространство известным значением заполнения.

  см.: H5Pset_fill_value(), H5Pget_fill_value(), H5Pfill_value_defined(),
  H5Pset_fill_time(), H5Pget_fill_time(), H5Pcreate(), H5Dcreate_anon()
  с: 1.6.0

  </details>

  **Реализация C:** [H5D.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1758)

  Источник: [H5D.c:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1734) · [H5Dpublic.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:46609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_103bd66a352cb855).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L58208)

  -------------------------------------------------------------------------- H5Diterate() перебирает все элементы данных в buffer memory `buf`, выполняя callback op один раз для каждого такого элемента данных.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Возвращает return value последнего operator, если оно ненулевое, или ноль, если были обработаны все элементы. В противном случае возвращает отрицательное значение.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Diterate`](../../docs/core_catalog/bindings/document.lm2#L58208):**

  ```lm2
  document\hdf5\hdf5\H5Diterate(input_buf input_type_id input_space_id input_op input_operator_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Diterate

  Цель: Эта процедура перебирает все элементы, выбранные в buffer memory.  callback вызывается один раз для каждого элемента, выбранного в dataspace.  Выборка в dataspace модифицируется так, что все элементы, которые уже прошли итерацию, удаляются из выборки, если итерация прерывается (с помощью function H5D_operator_t).
  возвращает ненулевое значение) в "middle" итерации и может быть перезапущен пользователем с того места, где он был остановлен.

  Примечание. Пока элементы "subtracting" из выделения не будут реализованы, выбор не изменяется.

  parameter:
  void *buf;          IN/OUT: pointer на buffer в memory, содержащий элементы для перебора.
  hid_t type_id;      IN: Datatype ID для элементов, хранящихся в BUF.
  hid_t space_id;     IN: Dataspace ID для BUF, также содержит выборку для перебора.
  H5D_operator_t op; IN: pointer function на подпрограмму, которая будет вызываться для каждого повторяющегося элемента в BUF.
  void *operator_data;    IN/OUT: pointer на любые определяемые пользователем данные, связанные с операцией.

  Информация об операции:
  H5D_operator_t определяется как:
  typedef herr_t (*H5D_operator_t)(void *elem, hid_t type_id,
  unsigned ndim, const hsize_t *point, void *operator_data);

  H5D_operator_t parameter:
  void *elem;         IN/OUT: pointer на элемент в memory, содержащий текущую точку.
  hid_t type_id;      IN: datatype ID для элементов, хранящихся в ELEM.
  unsigned NDIM;       IN: количество измерений для array POINT const hsize_t *point; IN: array, содержащий местоположение элемента в исходном dataspace.
  void *operator_data;    IN/OUT: pointer на любые определяемые пользователем данные, связанные с операцией.

  return value operator:
  Ноль заставляет iterator продолжать работу, возвращая ноль, когда все элементы обработаны.
  Позитивное значение заставляет iterator немедленно возвращать это положительное значение, указывая на успех короткого замыкания.  iterator можно перезапустить на следующем элементе.
  Отрицательное значение заставляет iterator немедленно возвращать это значение, что указывает на ошибку. iterator можно перезапустить на следующем элементе.

  внимание: в отличие от других iterator HDF5, эту операцию итерации нельзя перезапустить в точке выхода; второй вызов H5Diterate() всегда будет перезапускаться с самого начала.

  предупреждение: изменение выбора `space_id` во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1842)

  Источник: [H5D.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1785) · [H5Dpublic.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1394) · [Адаптер LMX: document.lm2:58189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58189)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0bc5f03784190de8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51984)

  ---------------------------------------------------------- H5Dread() считывает dataset, указанный его идентификатором dset_id, из файла в buffer memory приложения \p buf. Свойства передачи данных определяются argument \p dxpl_id. datatype memory (частичного) dataset идентифицируется идентификатором `mem_type_id.`. Часть dataset для чтения определяется `mem_space_id` и \p file_space_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Dread`](../../docs/core_catalog/bindings/document.lm2#L51984):**

  ```lm2
  document\hdf5\hdf5\H5Dread(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  file_space_id используется для указания только выбора в dataspace набора файловых данных. Любое dataspace, указанное в \p file_space_id, игнорируется библиотекой, и всегда используется dataspace dataset. `file_space_id` может быть константой
  #H5S_ALL, который указывает, что должно быть выбрано все dataspace файла, определенное текущими размерами dataset.

  mem_space_id используется для указания как dataspace в memory, так и выбора внутри этого dataspace. `mem_space_id` может быть константой #H5S_ALL, и в этом случае dataspace файла используется в качестве dataspace memory, а выбор, определенный с помощью \p file_space_id, используется для выбора в этом dataspace.
  mem_space_id также может быть константой #H5S_BLOCK, которая указывает, что предоставленный buffer представляет собой один непрерывный блок memory с тем же количеством элементов, которое указано в выборе file_space_id, что эквивалентно dataspace 1-D, содержащему это количество элементов и все выбранные элементы.

  Количество элементов, выбранных в dataspace memory \Emph{должно} быть равно количеству элементов, выбранных в dataspace файла.

  Описано поведение библиотеки для различных комбинаций допустимых идентификаторов dataspace #H5S_ALL и #H5S_BLOCK для parameter \p mem_space_id и `file_space_id`.
  ниже:

  <table>
  <tr>
  <th>mem_space_id</th>
  <th>file_space_id</th>
  <th>Behavior</th>
  </tr>
  <tr>
  <td>действительное dataspace ID</td>
  <td>действительное dataspace ID</td>
  <td>`mem_space_id`  указывает dataspace в memory и выбор внутри него. `file_space_id` определяет выбор в dataspace dataset файла. </td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>действительное dataspace ID</td>
  <td>dataspace dataset файла используется для dataspace файла, а выбор, указанный с помощью `file_space_id`, определяет выбор внутри него. Сочетание dataspace набора файловых данных и выбора из
  file_space_id также используется для memory. </td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>действительное dataspace ID</td>
  <td>dataspace dataset файла используется для dataspace файла, и выбор, указанный с помощью `file_space_id`, определяет выбор внутри него. buffer memory представляет собой pointer на непрерывный блок, состоящий из числа элементов, равного количеству элементов, выбранных в `file_space_id.`</td>
  </tr>
  <tr>
  <td>действительное dataspace. ID</td>
  <td>#H5S_ALL</td>
  <td>`mem_space_id`  определяет dataspace memory и выбор внутри него. Для выбора в dataspace dataset файла устанавливается выбор "all". </td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>#H5S_ALL</td>
  <td>dataspace dataset файла используется для dataspace memory, а для выбора в dataspace memory устанавливается выбор "all". Выбор в dataspace dataset файла установлен на выбор "all". </td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>#H5S_ALL</td>
  <td>Выбор в dataspace dataset файла установлен на выбор "all". buffer memory — это pointer на непрерывный блок, состоящий из числа элементов, равного количеству элементов в экстенте dataspace dataset файла. </td>
  </tr>
  </table>

  Пример H5D_examples.c, чтение

  Примечание. Если для dataset не было выделено места для хранения и определено значение заполнения, возвращаемый buffer `buf` заполняется значением заполнения.

  с: 1.0.0

  </details>

  **Реализация C:** [H5D.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1041)

  Источник: [H5Dpublic.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-831) · [Адаптер LMX: document.lm2:51968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51968) · [H5Dpublic.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:51968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8fc3c00ee71a347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L46072)

  **Форма вызова [`H5Dread_async`](../../docs/core_catalog/bindings/document.lm2#L46072):**

  ```lm2
  document\hdf5\hdf5\H5Dread_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  **Реализация C:** [H5D.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1067)

  Источник: [H5Dpublic.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1003) · [Адаптер LMX: document.lm2:46048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46048) · [H5Dpublic.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1770) · [Адаптер LMX: document.lm2:46048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46048)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a9a8602fac331af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L59305)

  ------------------------------------------------------------------------- H5Dread_multi() считывает данные из dataset `count`, идентификаторы которых указаны в array `dset_id`, из файла в несколько buffer memory приложения, перечисленных в array `buf`.

  **Результат:** \herr_t

  **Форма вызова [`H5Dread_multi`](../../docs/core_catalog/bindings/document.lm2#L59305):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- H5Dread_multi() считывает данные из dataset `count`, идентификаторы которых указаны в array `dset_id`, из файла в несколько buffer memory приложения, перечисленных в array `buf`. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory каждого dataset перечислены по идентификатору в array \p mem_type_id. Части каждого dataset для чтения перечислены по идентификатору в array `file_space_id`, а части каждого buffer memory приложения для чтения перечислены по идентификатору в array mem_space_id. Все parameter array имеют длину `count.`.

  Эта function даст те же результаты, что и вызовы `count` к H5Dread(). Информация, указанная в этой function об особенностях ее поведения, применима и к H5Dread_multi(). Однако, вызывая H5Dread_multi() вместо нескольких вызовов H5Dread(), библиотека может в некоторых случаях передавать информацию обо всей операции ввода-вывода файловому драйверу, что может повысить производительность.

  Все dataset должны находиться в одном файле HDF5, и каждый уникальный dataset может быть указан только один раз. Если эта function вызывается коллективно и параллельно, каждый ранг должен передавать точно такой же список dataset в dset_id, хотя другие parameter могут отличаться.

  с: 1.14.0

  см.: H5Dread()

  </details>

  **Реализация C:** [H5D.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1109)

  Источник: [H5Dpublic.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-951) · [Адаптер LMX: document.lm2:59286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59286) · [H5Dpublic.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-994) · [Адаптер LMX: document.lm2:59286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59286)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_57f0eec12f5f8042).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46330)

  **Форма вызова [`H5Dread_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46330):**

  ```lm2
  document\hdf5\hdf5\H5Dread_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  **Реализация C:** [H5D.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1139)

  Источник: [H5Dpublic.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:46303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46303) · [H5Dpublic.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1771) · [Адаптер LMX: document.lm2:46303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46303)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4ed27cdac5ff92b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L52039)

  ------------------------------------------------------------------------- H5Dvlen_get_buf_size() определяет количество byte, необходимое для хранения данных VL из dataset, используя \p space_id для выбора в dataset на диске и \p type_id для представления данных VL в memory. size возвращается с количеством byte, необходимых для хранения данных VL в memory.

  **Результат:** \herr_t

  **Форма вызова [`H5Dvlen_get_buf_size`](../../docs/core_catalog/bindings/document.lm2#L52039):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_get_buf_size(input_dset_id input_type_id input_space_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1889)

  Источник: [H5Dpublic.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1430) · [Адаптер LMX: document.lm2:52025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52025) · [H5Dpublic.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1455) · [Адаптер LMX: document.lm2:52025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29bbc2ca4004d2cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L52002)

  -------------------------------------------------------------------------- H5Dvlen_reclaim() освобождает buffer memory, созданные для хранения datatype VL.

  **Результат:** \herr_t

  \deprecation_note{H5Treclaim()}

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dvlen_reclaim`](../../docs/core_catalog/bindings/document.lm2#L52002):**

  ```lm2
  document\hdf5\hdf5\H5Dvlen_reclaim(input_type_id input_space_id input_dxpl_id input_buf)
  ```

  <a id="worked-capi_311b16c29a2c052b"></a>
  **Пример на LMX · `H5Dvlen_reclaim`**

  Проверим ответ HDF5 после `H5Dvlen_reclaim`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Dvlen_reclaim(type_id space_id dxpl_id buf)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `type_id` должен быть datatype, хранящимся в buffer. \p space_id описывает выбор buffer memory для освобождения находящихся внутри datatype VL. `dxpl_id` — это список свойств передачи dataset, который использовался для передачи ввода-вывода для создания buffer. А buf — это pointer на buffer, который нужно освободить.

  structure VL (`hvl_t`) в пользовательском buffer изменяются для обнуления информации VL после освобождения memory.

  Если для создания buffer использовались вложенные datatype VL, эта процедура освобождает их снизу вверх, освобождая всю memory, не создавая утечек memory.

  1.12.0 function устарела.

  -------------------------------------------------------------------------
  function: H5Dvlen_reclaim

  Цель: Освобождает buffer, выделенные для хранения данных переменной длины в memory.  Освобождает только данные VL в выделенной области, определенной в dataspace.  Список свойств передачи dataset необходим для поиска правильных method выделения/освобождения данных VL в buffer.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Ddeprec.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-306)

  Источник: [H5Ddeprec.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-293) · [H5Dpublic.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1961) · [Адаптер LMX: document.lm2:51989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_311b16c29a2c052b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51963)

  ---------------------------------------------------------- H5Dwrite() записывает (частичный) dataset, указанный его идентификатором `dset_id`, из buffer memory приложения \p buf в файл. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory (частичного) dataset идентифицируется идентификатором `mem_type_id.`. Часть dataset для записи определяется `mem_space_id` и `file_space_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dwrite`](../../docs/core_catalog/bindings/document.lm2#L51963):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite(input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `mem_type_id` представляет собой string фиксированной или переменной длины, важно установить длину string при определении datatype. Строковые datatype происходят от #H5T_C_S1 (или #H5T_FORTRAN_S1 для кодов Фортрана), размер которого по умолчанию равен 1. См. H5Tset_size() и Создание строковых datatype переменной длины.

  file_space_id используется для указания только выбора в dataspace dataset файла. Любое dataspace, указанное в \p file_space_id, игнорируется библиотекой, и всегда используется dataspace dataset. `file_space_id` может быть константой
  #H5S_ALL, который указывает, что должно быть выбрано все dataspace файла, определенное текущими размерами dataset.

  mem_space_id используется для указания как dataspace в memory, так и выбора внутри этого dataspace. `mem_space_id` может быть константой #H5S_ALL, и в этом случае dataspace файла используется в качестве dataspace memory, а выбор, определенный с помощью \p file_space_id, используется для выбора в этом dataspace.
  mem_space_id также может быть константой #H5S_BLOCK, которая указывает, что предоставленный buffer представляет собой один непрерывный блок memory с тем же количеством элементов, которое указано в выборе file_space_id, что эквивалентно dataspace 1-D, содержащему это количество элементов и все выбранные элементы.

  Описано поведение библиотеки для различных комбинаций допустимых идентификаторов dataspace, #H5S_ALL и #H5S_BLOCK для parameter \p mem_space_id и `file_space_id`.
  ниже:

  <table>
  <tr>
  <th>`mem_space_id`</th>
  <th>`file_space_id`</th>
  <th>Behavior</th>
  </tr>
  <tr>
  <td>действительное dataspace ID</td>
  <td>действительное dataspace ID</td>
  <td>`mem_space_id`  указывает dataspace в memory и выбор внутри него. `file_space_id` определяет выбор в dataspace dataset файла. </td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>действительное dataspace ID</td>
  <td>dataspace dataset файла используется для dataspace файла и выбора, указанного с помощью `file_space_id`.
  определяет выбор внутри него. Комбинация dataspace dataset файла и выбора из \p file_space_id также используется для memory. </td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>действительное dataspace ID</td>
  <td>dataspace dataset файла используется для dataspace файла, и выбор, указанный с помощью `file_space_id`, определяет выбор внутри него. buffer memory представляет собой pointer на непрерывный блок, состоящий из числа элементов, равного числу элементов, выбранных в `file_space_id.`</td>
  </tr>
  <tr>
  <td>действительное dataspace. ID</td>
  <td>#H5S_ALL</td>
  <td>`mem_space_id`  определяет dataspace memory и выбор внутри него. Выбор в dataspace dataset файла установлен на выбор "all". </td>
  </tr>
  <tr>
  <td>#H5S_ALL</td>
  <td>#H5S_ALL</td>
  <td>dataspace dataset файла используется для dataspace memory, а выбор в dataspace memory установлен на выбор "all". Выбор в dataspace dataset файла установлен на выбор "all". </td>
  </tr>
  <tr>
  <td>#H5S_BLOCK</td>
  <td>#H5S_ALL</td>
  <td>Выбор в dataspace dataset файла установлен на выбор "all". buffer memory является pointer на непрерывный блок, состоящий из количества элементов, равного числу элементов в экстенте dataspace dataset файла. </td>
  </tr>
  </table>
  Установка выбора "all" указывает, что будет выбрано все dataspace, определенное текущими размерами dataspace. Количество элементов, выбранных в dataspace memory, должно совпадать с количеством элементов, выбранных в dataspace файла.

  dxpl_id может быть константой #H5P_DEFAULT, и в этом случае используются свойства передачи данных по умолчанию.

  Запись в dataset не удастся, если файл HDF5 не был открыт с правами доступа на запись.

  Если время выделения пространства dataset установлено на
  #H5D_ALLOC_TIME_LATE или #H5D_ALLOC_TIME_INCR и пространство для dataset еще не выделено, это пространство выделяется при записи первых необработанных данных в dataset. Неиспользуемое пространство
  в dataset будут записаны значения заполнения одновременно, если для времени заполнения dataset установлено значение #H5D_FILL_TIME_IFSET или #H5D_FILL_TIME_ALLOC.

  \par_compr_note

  Пример обновления H5D_examples.c

  -------------------------------------------------------------------------
  function: H5Dwrite

  Цель: Записывает (частично) DSET из memory приложения BUF в файл. Часть dataset для записи определяется argument MEM_SPACE_ID и FILE_SPACE_ID. Точки данных преобразуются из текущего type (MEM_TYPE_ID) в datatype файла. Дополнительные свойства передачи данных можно передать этой function с помощью argument PLIST_ID.

  FILE_SPACE_ID может быть константой H5S_ALL, которая указывает, что необходимо обращаться ко всему dataspace файла.

  MEM_SPACE_ID может быть константой H5S_ALL, и в этом случае dataspace memory совпадает с dataspace файла, определенным при создании dataset.  MEM_SPACE_ID также может быть константой H5S_BLOCK, которая указывает, что предоставленный buffer представляет собой один непрерывный блок memory с тем же количеством элементов, которое указано в выборе FILE_SPACE_ID.

  Количество элементов в dataspace memory должно совпадать с количеством элементов в dataspace файла.

  PLIST_ID может быть константой H5P_DEFAULT, и в этом случае используются свойства передачи данных по умолчанию.

  Внимание: если схема хранения dataset — 'compact', необходимо соблюдать осторожность при параллельной записи данных в dataset. Необработанные данные компактного dataset кэшируются в memory и могут быть записаны в файл из любого параллельного процесса, поэтому параллельные приложения всегда должны пытаться записать в dataset идентичные данные из всех процессов.

  с: 1.0.0

  см.: H5Pset_fill_time(), H5Pset_alloc_time()

  </details>

  **Реализация C:** [H5D.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1350)

  Источник: [H5D.c:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1317) · [H5Dpublic.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1025) · [Адаптер LMX: document.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51946)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90def09158f4d107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

  <a id="scenario-more_data_hdf5_dataset"></a>
  **Сохранить набор данных HDF5**

  Создадим файл HDF5 и одномерный набор samples из трёх целых. Пространство данных описывает форму массива, а тип файла задаёт переносимую запись 32-битных целых.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/scientific_formats_hdf5.lm2"

  Hdf5Dataset:
      return: int
      run:
          [1]document\hdf5\hdf5\hsize_t: dimensions := [3]
          [3]int:
              input := [2, 4, 8]
              output
          document\hdf5\hdf5\hid_t: file := document\hdf5\H5Fcreate("samples.h5", Hdf5Native\H5F_ACC_TRUNC(), Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(file >= 0)
          document\hdf5\hdf5\hid_t: space := document\hdf5\H5Screate_simple(1, @dimensions[0], 0)
          Standard\assert(space >= 0)
          document\hdf5\hdf5\hid_t: dataset := document\hdf5\H5Dcreate2(file, "samples", Hdf5Native\H5T_STD_I32LE(), space, Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(dataset >= 0)
          Standard\assert(document\hdf5\H5Dwrite(dataset, Hdf5Native\H5T_NATIVE_INT(), Hdf5Native\H5S_ALL(), Hdf5Native\H5S_ALL(), Hdf5Native\H5P_DEFAULT(), @input[0]) >= 0)
          Standard\assert(document\hdf5\H5Dclose(dataset) >= 0 && document\hdf5\H5Sclose(space) >= 0 && document\hdf5\H5Fclose(file) >= 0)
          file := document\hdf5\H5Fopen("samples.h5", Hdf5Native\H5F_ACC_RDONLY(), Hdf5Native\H5P_DEFAULT())
          Standard\assert(file >= 0)
          dataset := document\hdf5\H5Dopen2(file, "samples", Hdf5Native\H5P_DEFAULT())
          Standard\assert(dataset >= 0)
          Standard\assert(document\hdf5\H5Dread(dataset, Hdf5Native\H5T_NATIVE_INT(), Hdf5Native\H5S_ALL(), Hdf5Native\H5S_ALL(), Hdf5Native\H5P_DEFAULT(), @output[0]) >= 0)
          Standard\assert(Standard\memcmp(@input[0], @output[0], 3 * sizeof(input[0])) = 0)
          Standard\assert(document\hdf5\H5Dclose(dataset) >= 0 && document\hdf5\H5Fclose(file) >= 0 && Standard\remove("samples.h5") = 0)
          Standard\puts("HDF5 samples: 2, 4, 8")
          return: 0
  ```

  После повторного открытия библиотека преобразует сохранённые значения к native int и возвращает 2, 4, 8. Закроем каждый дескриптор в порядке владения и удалим файл.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hdf5_dataset.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hdf5_dataset.lm3&lang=ru&ref=main#line-1)

- [`document\hdf5\H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L46043)

  ------------------------------------------------------------------------- function: H5Dwrite_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dwrite_async`](../../docs/core_catalog/bindings/document.lm2#L46043):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_async(input_app_file input_app_func input_app_line input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: для асинхронного VOL с token запроса.

  </details>

  **Реализация C:** [H5D.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1376)

  Источник: [H5D.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1366) · [H5Dpublic.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1229) · [Адаптер LMX: document.lm2:46016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46016)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3e9487251c6ce12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L59281)

  ------------------------------------------------------------------------- H5Dwrite_multi() записывает данные в dataset `count`, идентификаторы которых указаны в array `dset_id`, из нескольких buffer memory приложения, перечисленных в array `buf`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dwrite_multi`](../../docs/core_catalog/bindings/document.lm2#L59281):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi(input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- H5Dwrite_multi() записывает данные в dataset `count`, идентификаторы которых указаны в array `dset_id`, из нескольких buffer memory приложения, перечисленных в array `buf`. Свойства передачи данных определяются argument `dxpl_id.`. datatype memory каждого dataset перечислены по идентификатору в array `mem_type_id`. Части каждого dataset, подлежащие записи, перечислены по идентификатору в array \p file_space_id, а части каждого buffer memory приложения, из которого осуществляется запись, перечислены по идентификатору в array `mem_space_id`. Все parameter array имеют длину `count.`.

  Эта function даст те же результаты, что и вызовы `count` к H5Dwrite(). Информация, указанная в документации этой function об особенностях ее поведения, также применима к H5Dwrite_multi().
  Однако, вызывая H5Dwrite_multi() вместо нескольких вызовов H5Dwrite(), библиотека может в некоторых случаях передавать информацию обо всей операции ввода-вывода файловому драйверу, что может повысить производительность.

  Все dataset должны находиться в одном файле HDF5, и каждый уникальный dataset может быть указан только один раз. Если эта function вызывается коллективно и параллельно, каждый ранг должен передавать точно такой же список dataset в dset_id, хотя другие parameter могут отличаться.

  -------------------------------------------------------------------------
  function: H5Dwrite_multi

  Назначение: Мультиверсия H5Dwrite(), которая записывает выборки из BUF memory приложения в несколько dataset в файле.

  с: 1.14.0

  см.: H5Dwrite()

  </details>

  **Реализация C:** [H5D.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1419)

  Источник: [H5D.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1408) · [H5Dpublic.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:59261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59261)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_966b54bc358fdcf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46365)

  ------------------------------------------------------------------------- function: H5Dwrite_multi_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dwrite_multi_async`](../../docs/core_catalog/bindings/document.lm2#L46365):**

  ```lm2
  document\hdf5\hdf5\H5Dwrite_multi_async(input_app_file input_app_func input_app_line input_count input_dset_id input_mem_type_id input_mem_space_id input_file_space_id input_dxpl_id input_buf input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная запись элементов dataset в несколько dataset.

  </details>

  **Реализация C:** [H5D.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1449)

  Источник: [H5D.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1438) · [H5Dpublic.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1243) · [Адаптер LMX: document.lm2:46335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_658c26e7403a8afb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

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

- [`document\hdf5\H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L42858)

  ------------------------------------------------------------------------- function: H5Dclose

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dclose`](../../docs/core_catalog/bindings/document.lm2#L42858):**

  ```lm2
  document\hdf5\hdf5\H5Dclose(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Закрывает доступ к dataset и освобождает используемые им ресурсы. Незаконно впоследствии использовать тот же dataset ID в вызовах других function dataset.

  </details>

  **Реализация C:** [H5D.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-463)

  Источник: [H5D.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-451) · [H5Dpublic.h:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1742) · [Адаптер LMX: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6febc02ca9f8a542).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L45742)

  ------------------------------------------------------------------------- function: H5Dclose_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dclose_async`](../../docs/core_catalog/bindings/document.lm2#L45742):**

  ```lm2
  document\hdf5\hdf5\H5Dclose_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Dclose.

  </details>

  **Реализация C:** [H5D.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-493)

  Источник: [H5D.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-483) · [H5Dpublic.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1750) · [Адаптер LMX: document.lm2:45725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45725)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc1bcb2841a922a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L50432)

  ------------------------------------------------------------------------- H5Dcreate1() создает dataset с именем `name` в местоположении, указанном идентификатором `loc_id.` `loc_id` , который может быть файлом, группой, dataset, именованным datatype или атрибутом. Если для `loc_id` указан атрибут, dataset или именованный datatype, то dataset будет создан в том месте, где прикреплен атрибут, dataset или именованный datatype.

  **Результат:** \hid_t{dataset}

  \deprecation_note{H5Dcreate2() или макрос H5Dcreate()}

  Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dcreate1`](../../docs/core_catalog/bindings/document.lm2#L50432):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate1(input_loc_id input_name input_type_id input_space_id input_dcpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  имя может быть относительным путем, основанным на `loc_id`, или абсолютным путем от корня файла. Для использования этой function необходимо, чтобы все промежуточные группы, указанные в пути, уже существовали.

  datatype и dataspace dataset определяются `type_id` и space_id соответственно. Это datatype и dataspace dataset в том виде, в котором они будут существовать в файле, которые могут отличаться от datatype и dataspace в memory приложения.

  Имена внутри группы уникальны: H5Dcreate1() вернет ошибку, если ссылка с именем, указанным в name, уже существует в месте, указанном в `loc_id.`.

  Как и в случае с любым object в группе, длина имени dataset не ограничена.

  dcpl_id — это список свойств #H5P_DATASET_CREATE, созданный с помощью \p H5Dcreate1() и инициализированный с помощью различных function списка свойств, описанных в разделе «Интерфейс списка свойств».

  H5Dcreate() и H5Dcreate_anon() возвращают ошибку, если datatype dataset включает datatype переменной длины (VL), а значение заполнения не определено, т. е. в списке свойств создания dataset установлено значение `NULL`. Такой datatype VL может быть включен напрямую, косвенно включен как часть составного datatype или type array или косвенно включен как часть вложенного составного datatype или type array.

  H5Dcreate() и H5Dcreate_anon() возвращают идентификатор dataset в случае успеха или отрицательное значение в случае неудачи. Идентификатор dataset в конечном итоге должен быть закрыт путем вызова H5Dclose(), чтобы освободить используемые им ресурсы.

  См. H5Dcreate_anon() для обсуждения различий между H5Dcreate() и H5Dcreate_anon().

  Библиотека HDF5 предоставляет гибкие средства указания значения заполнения, указания, когда пространство будет выделено для dataset, а также указания, когда значения заполнения будут записаны в dataset.

  1.8.0 function H5Dcreate() переименована в H5Dcreate1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Dcreate1

  Цель: Создает новый dataset с именем NAME по адресу LOC_ID, открывает dataset для доступа и связывает с этим dataset константу и начальные постоянные свойства, включая type каждой точки данных, хранящейся в файле (TYPE_ID), размер dataset (SPACE_ID) и другие исходные разные свойства (DCPL_ID).

  Все argument копируются в dataset, поэтому вызывающая сторона может получать новые type, dataspace и parameter создания из старых и повторно использовать их в вызовах для создания других dataset.

  начиная с: 1.0.0

  см.: H5Dopen2(), H5Dclose(), H5Tset_size()

  </details>

  **Реализация C:** [H5Ddeprec.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-98)

  Источник: [H5Ddeprec.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-71) · [H5Dpublic.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1822) · [Адаптер LMX: document.lm2:50412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a91500c86416c558).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L50527)

  ------------------------------------------------------------------------- H5Dcreate2() создает новый dataset с именем `name` в месте, указанном `loc_id`, и связывает постоянные и начальные постоянные свойства с этим dataset, включая datatype `dtype_id`, dataspace `space_id` и другие свойства, указанные в списке свойств создания dataset. `dcpl_id` и список свойств доступа `dapl_id` соответственно. После создания dataset открывается для доступа.

  **Результат:** \hid_t{dataset}

  Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dcreate2`](../../docs/core_catalog/bindings/document.lm2#L50527):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate2(input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id может указывать файл, группу, dataset, именованный datatype или атрибут.  Если указан атрибут, dataset или именованный datatype, то dataset будет создан в том месте, где прикреплен атрибут, dataset или именованный datatype.

  name может быть либо абсолютным путем в файле, либо относительным путем от `loc_id`, именующим dataset.

  Если `dtype_id` является зафиксированным datatype и если расположение файла, связанное с зафиксированным datatype, отличается от местоположения файла, в котором будет создан dataset, datatype копируется и преобразуется в временный type.

  Список свойств создания ссылок, `lcpl_id`, управляет созданием ссылок, по которым осуществляется доступ к новому dataset, а также созданием любых промежуточных групп, которые могут отсутствовать.

  Свойства datatype и dataspace, а также списки свойств создания и доступа к dataset прикрепляются к dataset, поэтому вызывающая сторона может получать новые datatype, dataspace, а также свойства создания и доступа из старых и повторно использовать их в вызовах для создания дополнительных dataset.  После создания dataset можно читать или записывать. Читая данные из dataset, который ранее не был записан, библиотека HDF5 вернет значения заполнения по умолчанию или определяемые пользователем.

  Пример создания H5D_examples.c

  -------------------------------------------------------------------------
  function: H5Dcreate2

  Цель: Создает новый dataset с именем NAME по адресу LOC_ID, открывает dataset для доступа и связывает с этим dataset константу и исходные постоянные свойства, включая type каждой точки данных, хранящейся в файле (TYPE_ID), размер dataset (SPACE_ID) и другие исходные разные свойства (DCPL_ID).

  Все argument копируются в dataset, поэтому вызывающая сторона может получать новые type, dataspace и parameter создания из старых и повторно использовать их в вызовах
  создать другие dataset.

  начиная с: 1.8.0

  см.: H5Dopen2(), H5Dclose(), H5Tset_size()

  </details>

  **Реализация C:** [H5D.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-179)

  Источник: [H5D.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-152) · [H5Dpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:50505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aa81feb52d639e90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43343)

  -------------------------------------------------------------------------- loc_id может указывать файл, группу, dataset, именованный datatype или атрибут. Если указан атрибут, dataset или именованный datatype, то dataset будет создан в том месте, где прикреплен атрибут, dataset или именованный datatype.

  **Результат:** Успех: object ID нового dataset. На этом этапе dataset готов получить необработанные данные. Попытка прочитать необработанные данные из dataset, вероятно, вернет значение заполнения. Перед закрытием dataset должен быть связан с иерархией групп, иначе он будет удален. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43343):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_anon(input_loc_id input_type_id input_space_id input_dcpl_id input_dapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype и dataspace dataset определяются type_id и `space_id` соответственно. Это datatype и dataspace dataset в том виде, в котором они будут существовать в файле, которые могут отличаться от datatype и dataspace в memory приложения.

  H5Dcreate_anon() возвращает новый идентификатор dataset. Используя этот идентификатор, новый dataset должен быть связан с файловой structure HDF5 с помощью H5Olink(), иначе он будет удален при закрытии файла.

  -------------------------------------------------------------------------
  function: H5Dcreate_anon

  Цель: Создает новый dataset с именем NAME по адресу LOC_ID, открывает dataset для доступа и связывает с этим dataset константу и исходные постоянные свойства, включая type каждой точки данных, хранящейся в файле (TYPE_ID), размер dataset (SPACE_ID) и другие исходные разные свойства (DCPL_ID).

  Все argument копируются в dataset, поэтому вызывающей стороне разрешено получать новые type, dataspace и parameter создания из старых и повторно использовать их в вызовах для создания других dataset.

  Полученный ID должен быть связан с файлом с помощью H5Olink, иначе он будет удален при закрытии.

  начиная с: 1.8.0

  см.: H5Olink(), H5Dcreate()

  </details>

  **Реализация C:** [H5D.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-273)

  Источник: [H5D.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-240) · [H5Dpublic.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:43325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43325)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_01dcc2738ca9c1cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45207)

  ------------------------------------------------------------------------- function: H5Dcreate_async

  **Результат:** Успех: dataset ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45207):**

  ```lm2
  document\hdf5\hdf5\H5Dcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_space_id input_lcpl_id input_dcpl_id input_dapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Dcreate.

  </details>

  **Реализация C:** [H5D.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-206)

  Источник: [H5D.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-195) · [H5Dpublic.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:45181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_92fb554fc0933dda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L42865)

  Внутренние процедуры API

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ddebug`](../../docs/core_catalog/bindings/document.lm2#L42865):**

  ```lm2
  document\hdf5\hdf5\H5Ddebug(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Ddebug

  Назначение: печатает различную информацию о dataset.  В настоящее время эта function не документируется в API.

  </details>

  **Реализация C:** [H5Ddbg.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddbg.c&lang=ru#line-63)

  Источник: [H5Ddbg.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddbg.c&lang=ru#line-52) · [H5Dpublic.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1756) · [Адаптер LMX: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e61a33257dbe5454).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L51580)

  -------------------------------------------------------------------------- H5Dextend() проверяет, что dataset имеет размер не менее `size`, расширяя его при необходимости. Длина `size` такая же, как длина dataspace изменяемого dataset.

  **Результат:** \herr_t

  \deprecation_note{H5Dset_extent()}

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dextend`](../../docs/core_catalog/bindings/document.lm2#L51580):**

  ```lm2
  document\hdf5\hdf5\H5Dextend(input_dset_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно применить к следующим dataset:
  Любой dataset с неограниченными размерами. dataset с фиксированными размерами, если текущие размеры размеров меньше максимальных размеров, установленных с помощью `maxdims` (см. H5Screate_simple()).

  Пространство на диске немедленно выделяется для нового экстента dataset, если для времени выделения пространства dataset установлено значение
  #H5D_ALLOC_TIME_EARLY. Значения заполнения будут записаны в dataset, если для времени заполнения dataset установлено значение #H5D_FILL_TIME_IFSET или
  #H5D_FILL_TIME_ALLOC. (См. H5Pset_fill_time() и H5Pset_alloc_time().)

  Эта function гарантирует, что размеры dataset будут не меньше размеров, указанных в parameter size. function H5Dset_extent() необходимо использовать, если размеры измерений dataset необходимо уменьшить.

  1.8.0 function устарела в этом выпуске. В этом выпуске синтаксис размера parameter изменен на \TText{const hsize_t size[]}.

  -------------------------------------------------------------------------
  function: H5Dextend

  Цель: эта function гарантирует, что размер dataset не меньше SIZE. Размерность SIZE такая же, как dataspace изменяемого dataset.

  Примечание. Устарело в пользу H5Dset_extent.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Ddeprec.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-222)

  Источник: [H5Ddeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ddeprec.c&lang=ru#line-208) · [H5Dpublic.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1921) · [Адаптер LMX: document.lm2:51568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51568)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08f60e28328ff5f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L42873)

  ------------------------------------------------------------------------- function: H5Dflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dflush`](../../docs/core_catalog/bindings/document.lm2#L42873):**

  ```lm2
  document\hdf5\hdf5\H5Dflush(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Очищает все buffer, связанные с dataset.

  </details>

  **Реализация C:** [H5D.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2055)

  Источник: [H5D.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2045) · [H5Dpublic.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1594) · [Адаптер LMX: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fceb3cc9d2c7b373).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L42881)

  ------------------------------------------------------------------------- function: H5Dformat_convert (внутренняя)

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dformat_convert`](../../docs/core_catalog/bindings/document.lm2#L42881):**

  ```lm2
  document\hdf5\hdf5\H5Dformat_convert(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Для фрагментированных:
  Преобразуйте type индексации чанка в версию 1 B-tree, если нет. Для компактного/непрерывного:
  Понизьте версию макета до 3, если она выше 3. Для виртуального:
  Нет преобразования

  </details>

  **Реализация C:** [H5D.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2139)

  Источник: [H5D.c:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2124) · [H5Dpublic.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1758) · [Адаптер LMX: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6871b91b1aa51b75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L51616)

  ---------------------------------------------------------- H5Dgather() извлекает данные из выборки в предоставленном buffer src_buf и передает их предоставленной callback op в непрерывной форме.

  **Результат:** \herr_t

  **Форма вызова [`H5Dgather`](../../docs/core_catalog/bindings/document.lm2#L51616):**

  ```lm2
  document\hdf5\hdf5\H5Dgather(input_src_space_id input_src_buf input_type_id input_dst_buf_size input_dst_buf input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dataspace `src_space_id` описывает как размеры исходного buffer, так и выбор внутри исходного buffer для сбора данных.

  src_buf должен быть не меньше размера собранных данных, то есть количество элементов в экстенте `src_space_id`, умноженное на размер в byte `type_id.`.

  datatype `type_id` описывает данные как в исходном, так и в целевом buffer. Эта информация используется для расчета размера элемента.

  Данные собираются в `dst_buf`, который должен быть достаточно большим, чтобы хранить все данные, если callback `op` не предусмотрена.

  op — это callback, которая обрабатывает собранные данные.
  Это необязательно, если `dst_buf` достаточно велик для хранения всех собранных данных; требуется иное.

  Если callback не указана, H5Dgather() просто собирает данные в `dst_buf` и возвращает результат. Если предусмотрена callback, H5Dgather() повторно собирает до `dst_buf_size` byte для обработки сериализованных данных.

  callback `op` должна обрабатывать, сохранять или иным образом использовать данные, возвращенные в `dst_buf`, перед возвратом, поскольку buffer будет перезаписан, если это не последний вызов callback. Эта function будет вызываться повторно до тех пор, пока все собранные элементы не будут переданы callback в `dst_buf.`. callback должна возвращать ноль (0), чтобы указать на успех, и отрицательное значение, чтобы указать на неудачу.

  \callback_note

  с: 1.10.2

  </details>

  **Реализация C:** [H5D.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-1645)

  Источник: [H5Dpublic.h:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1659) · [Адаптер LMX: document.lm2:51595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51595) · [H5Dpublic.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1718) · [Адаптер LMX: document.lm2:51595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_446f4fc0e25fb30e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42810)

  ------------------------------------------------------------------------- function: H5Dget_access_plist

  **Результат:** Успех: ID для копии списка свойств доступа к dataset.  Шаблон следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42810):**

  ```lm2
  document\hdf5\hdf5\H5Dget_access_plist(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств доступа к dataset.

  Описание: H5Dget_access_plist возвращает идентификатор списка свойств доступа к dataset для указанного dataset.

  parameter cache фрагментов в возвращаемых списках свойств будут теми же, что используются dataset.  Если свойства в списке свойств доступа к файлу использовались для определения конфигурации cache фрагментов dataset, то эти свойства будут присутствовать в возвращенном списке свойств доступа к dataset.  Если dataset не использует фрагментированный макет, свойства cache фрагментов будут установлены по умолчанию.  Свойства cache фрагментов в возвращенном списке считаются «установленными», и любое использование этого списка переопределит соответствующие свойства в списке свойств доступа к файлу.

  Для всех свойств доступа к ссылкам в возвращенном списке будут установлены значения по умолчанию.

  </details>

  **Реализация C:** [H5D.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-805)

  Источник: [H5D.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-774) · [H5Dpublic.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-588) · [Адаптер LMX: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_daab6f9dd632aff6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42818)

  ------------------------------------------------------------------------- function: H5Dget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания dataset.  Шаблон следует освободить, вызвав H5P_close().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42818):**

  ```lm2
  document\hdf5\hdf5\H5Dget_create_plist(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: возвращает копию списка свойств создания dataset.

  </details>

  **Реализация C:** [H5D.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-747)

  Источник: [H5D.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-733) · [H5Dpublic.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-553) · [Адаптер LMX: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ab20eed975c4a66d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L42846)

  ------------------------------------------------------------------------- function: H5Dget_offset

  **Результат:** Успех: адрес dataset.

  Ошибка: HADDR_UNDEF (также может быть допустимым return value!)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_offset`](../../docs/core_catalog/bindings/document.lm2#L42846):**

  ```lm2
  document\hdf5\hdf5\H5Dget_offset(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает адрес dataset в файле.

  </details>

  **Реализация C:** [H5D.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-888)

  Источник: [H5D.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-876) · [H5Dpublic.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-829) · [Адаптер LMX: document.lm2:42838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42838)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_409fe26fb32392ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L42826)

  ------------------------------------------------------------------------- function: H5Dget_space

  **Результат:** Успех: ID для копии dataspace.  dataspace должно быть освобождено путем вызова H5Sclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_space`](../../docs/core_catalog/bindings/document.lm2#L42826):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: возвращает копию файлового dataspace для dataset.

  </details>

  **Реализация C:** [H5D.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-597)

  Источник: [H5D.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-583) · [H5Dpublic.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_70fa8944cb0cd9da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L45763)

  ------------------------------------------------------------------------- function: H5Dget_space_async

  **Результат:** Успех: ID для копии dataspace.  dataspace должно быть освобождено путем вызова H5Sclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_space_async`](../../docs/core_catalog/bindings/document.lm2#L45763):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_async(input_app_file input_app_func input_app_line input_dset_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Dget_space.

  </details>

  **Реализация C:** [H5D.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-625)

  Источник: [H5D.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-611) · [H5Dpublic.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:45746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45746)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_95d39270edf32678).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L53316)

  ---------------------------------------------------------- H5Dget_space_status() определяет, выделено ли место для dataset `dset_id.`

  **Результат:** \herr_t

  **Форма вызова [`H5Dget_space_status`](../../docs/core_catalog/bindings/document.lm2#L53316):**

  ```lm2
  document\hdf5\hdf5\H5Dget_space_status(input_dset_id input_allocation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: \Bold{BUG:} До выпусков HDF5 1.14.0, 1.12.2  и 1.10.9  функция H5Dget_space_status() могла возвращать неверные значения состояния распределения пространства для dataset с примененными к ним фильтрами. H5Dget_space_status() вычислил статус выделения пространства, сравнив сумму размеров всех выделенных фрагментов в dataset с общим размером данных dataset, рассчитанным как количество элементов в dataspace dataset, умноженное на размер datatype dataset.

  Если к dataset были применены какие-либо фильтры сжатия и фрагменты dataset были успешно сжаты, сумма размеров выделенных фрагментов dataset обычно всегда будет меньше общего размера данных dataset, и H5Dget_space_status() никогда не вернет `H5D_SPACE_STATUS_ALLOCATED`.

  с: 1.6.0

  </details>

  **Реализация C:** [H5D.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-668)

  Источник: [H5Dpublic.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:53306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53306) · [H5Dpublic.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:53306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53306)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9dd2def1f4998fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42904)

  -------------------------------------------------------------------------- Для смежных dataset возвращаемый размер равен текущему выделенному размеру необработанных данных. Для нефильтрованных фрагментированных dataset возвращаемый размер равен количеству выделенных фрагментов, умноженному на размер фрагмента. Для отфильтрованных фрагментированных dataset возвращаемый размер — это пространство, необходимое для хранения отфильтрованных данных. Например, если используется фильтр сжатия, H5Dget_storage_size() вернет общее пространство, необходимое для хранения сжатых фрагментов.

  **Результат:** Успех: объем места для хранения, выделенного для dataset, не считая метаданных. return value может быть нулевым, если данные не были сохранены.

  Провал: ноль

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42904):**

  ```lm2
  document\hdf5\hdf5\H5Dget_storage_size(input_dset_id)
  ```

  <a id="worked-capi_08a1add6458fb598"></a>
  **Пример на LMX · `H5Dget_storage_size`**

  Соберём входные данные для `H5Dget_storage_size` в одном описании метода.

  ```lm2
  ReadH5DgetStorageSize:
      document\hdf5\hdf5\hid_t: dset_id
      return: document\hdf5\hdf5\hsize_t
      run:
          return: document\hdf5\hdf5\H5Dget_storage_size(dset_id)
  ```

  При вызове `run` получим значение типа `hsize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Dget_storage_size

  Цель: Возвращает объем памяти, необходимый для dataset. Для фрагментированных dataset это количество выделенных фрагментов, умноженное на размер фрагмента.

  Примечание. Обратите внимание, что H5Dget_storage_size() обычно не является подходящей function для определения объема memory, необходимой для работы с dataset. В таких обстоятельствах вы должны определить количество точек данных в dataset и размер отдельного элемента dataset. H5Sget_simple_extent_npoints() и H5Tget_size() можно использовать для расчета этой суммы.

  предупреждение: H5Dget_storage_size() не различает 0 (ноль), значение, возвращаемое для размера storage dataset без сохраненных значений, и 0 (ноль), значение, возвращаемое для указания на ошибку.

  с: 1.2.0

  </details>

  **Реализация C:** [H5D.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-848)

  Источник: [H5D.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-832) · [H5Dpublic.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:42893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08a1add6458fb598).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L42834)

  ------------------------------------------------------------------------- function: H5Dget_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Dget_type`](../../docs/core_catalog/bindings/document.lm2#L42834):**

  ```lm2
  document\hdf5\hdf5\H5Dget_type(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию datatype файла для dataset.

  </details>

  **Реализация C:** [H5D.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-706)

  Источник: [H5D.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-692) · [H5Dpublic.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-530) · [Адаптер LMX: document.lm2:42802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42802)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_172feab45dbe0796).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L42889)

  ------------------------------------------------------------------------- function: H5Drefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Drefresh`](../../docs/core_catalog/bindings/document.lm2#L42889):**

  ```lm2
  document\hdf5\hdf5\H5Drefresh(input_dset_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: обновляет все buffer, связанные с dataset.

  </details>

  **Реализация C:** [H5D.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2096)

  Источник: [H5D.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5D.c&lang=ru#line-2086) · [H5Dpublic.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Dpublic.h&lang=ru#line-1618) · [Адаптер LMX: document.lm2:42850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42850)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4e926ea0b54ecc35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
