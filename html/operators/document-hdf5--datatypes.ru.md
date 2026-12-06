# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L36111) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datatypes"></a>
## Типы данных

Тип HDF5 описывает размер, порядок байтов и состав элемента: число, строку, массив или compound. Его можно построить, сравнить и использовать при передаче данных; изменяемый тип закрывают после работы.

### Параметры типов и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `lock_count`, `acquired`, `count`, `num_threads` | Состояние блокировки H5TS: число захватов, признак успешного получения и количество потоков. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L53456)

  HDF5 global library lock routines

  **Результат:** Non-negative on success / Negative on failure

  --------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_acquire(lock_count := input_lock_count; acquired := input_acquired)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TS.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L74) · [H5TSdevelop.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_50460e24e50df682).

- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L53738)

  -------------------------------------------------------------------------- Function: H5TSmutex_get_attempt_count

  **Результат:** Non-negative on success / Negative on failure

  Programmer:  Houjun Tang
  June 24, 2019

  --------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_get_attempt_count(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TS.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L103) · [H5TSdevelop.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1b56109f4d003fe2).

- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L53750)

  -------------------------------------------------------------------------- Function: H5TSmutex_release

  **Результат:** Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_release(lock_count := input_lock_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TS.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L127) · [H5TSdevelop.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_47af2c3ad88d2863).

- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L53809)

  H5TSset_internal_threads() directs the HDF5 library to us num_threads threads to accelerate parallelizable operations.

  **Результат:** \herr_t

  Non-negative on success / Negative on failure
  --------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5TSset_internal_threads(num_threads := input_num_threads)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5TS.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L159) · [H5TSpublic.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSpublic.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_05b8e443f7e4c8ab).

- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L39401)

  H5Tset_cset() sets the character set to be used in a dataset with a string or character datatype.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_cset(type_id := input_type_id; cset := input_cset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcset.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L65) · [H5Tpublic.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_215755e41005b713).

- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L48194)

  H5Tset_ebias() sets the exponent bias of a floating-point type.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_ebias(type_id := input_type_id; ebias := input_ebias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L167) · [H5Tpublic.h:2914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cbb0994cd6fcac71).

- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L48608)

  H5Tset_fields() sets the locations and sizes of the various floating-point bit fields. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_fields(type_id := input_type_id; spos := input_spos; epos := input_epos; esize := input_esize; mpos := input_mpos; msize := input_msize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L75) · [H5Tpublic.h:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2876)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_28b3da9970e88326).

- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L39466)

  H5Tset_inpad() If any internal bits of a floating point-type are unused (that is, those significant bits which are not part of the sign, exponent, or mantissa), then H5Tset_inpad() will be filled according to the value of the padding value property inpad. Valid padding types are: this H5T_pad_t_snip

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_inpad(type_id := input_type_id; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L310) · [H5Tpublic.h:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_0faaa69725511b6b).

- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L39432)

  H5Tset_norm() sets the mantissa normalization of a floating-point datatype. Valid normalization types are: this H5T_norm_t_snip

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_norm(type_id := input_type_id; norm := input_norm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L236) · [H5Tpublic.h:2930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2930)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9ecade3369b613cb).

- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L48211)

  H5Tset_offset() sets the bit offset of the first significant bit. The significant bits of an atomic datum can be offset from the beginning of the memory for that datum by an amount of padding. The offset property specifies the number of bits of padding that appear “to the right of” the value. That is, if we have a 32-bit datum with 16-bits of precision having the value 0x1122, then it will be laid out in memory as (from small byte address toward larger byte addresses): If the offset is incremented then the total size is incremented also if necessary to prevent significant bits of the value from hanging over the edge of the datatype.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Toffset.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L120) · [H5Tpublic.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2803)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_07109a604cd98d8f).

- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L39449)

  H5Tset_order() sets the byte order of a datatype.\n Byte order can currently be set to any of the following: this H5T_order_t_snip #H5T_ORDER_MIXED (3) is a valid value for order only when returned by the function H5Tget_order(); it cannot be set with H5Tset_order().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_order(type_id := input_type_id; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Torder.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L159) · [H5Tpublic.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b424179bd754d289).

- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L39483)

  H5Tset_pad() sets the least and most-significant bits padding types. Available values are: \padding_type

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_pad(type_id := input_type_id; lsb := input_lsb; msb := input_msb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpad.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpad.c#L62) · [H5Tpublic.h:2840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_492f7dc636809e9c).

- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L48226)

  H5Tset_precision() sets the precision of an atomic datatype. The precision is the number of significant bits which, unless padding is present, is 8 times larger than the value returned by H5Tget_size().

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_precision(type_id := input_type_id; prec := input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tprecis.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L97) · [H5Tpublic.h:2770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f6dbb04b9c86811c).

- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L39498)

  H5Tset_sign() sets the sign property for an integer type: \sign_prop

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_sign(type_id := input_type_id; sign := input_sign)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfixed.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L88) · [H5Tpublic.h:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7f98079849508380).

- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L48240)

  H5Tset_size() sets the total size, `size`, in bytes, for a datatype.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_size(type_id := input_type_id; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3070) · [H5Tpublic.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_64f4825519d26d70).

- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L39513)

  H5Tset_strpad() defines the type of padding used for a string datatype.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_strpad(type_id := input_type_id; strpad := input_strpad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tstrpad.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L65) · [H5Tpublic.h:3002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c768ec7712a6fbb).

- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L41819)

  H5Tset_tag() tags an opaque datatype `type` with a descriptive ASCII identifier, `tag.`

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tset_tag(type := input_type; tag := input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Topaque.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L26) · [H5Tpublic.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_77cce7978304ee44).

### Создание, именование и преобразование типов

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `base_id`, `member_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `lcpl_id`, `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `offset` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `name`, `ndims`, `dim`, `member_id`, `parent_id`, `value` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |
| `src_id`, `dst_id`, `pers`, `func`, `nelmts`, `buf`, `background`, `pcdata` | Исходный/целевой тип преобразования, число элементов и изменяемый буфер. Background предоставляет дополнительную память; func/pcdata задают зарегистрированный конвертер и его состояние. |

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L45350)

  H5Tarray_create1() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Результат:** \hid_t{array datatype}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create1(base_id := input_base_id; ndims := input_ndims; dim := input_dim; perm := input_perm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:3230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3230) · [H5Tpublic.h:3265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e6ce748c51d49c5d).

- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L49076)

  H5Tarray_create2() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.

  **Результат:** \hid_t{array datatype}

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create2(base_id := input_base_id; ndims := input_ndims; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1944) · [H5Tpublic.h:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a77ce635069ed867).

- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L37874)

  ------------------------------------------------------------------------- Function: H5Tclose

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tclose(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2661) · [H5Tpublic.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f4001680d6069497).

- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L51125)

  ------------------------------------------------------------------------- Function: H5Tclose_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tclose_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; type_id := input_type_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2692) · [H5Tpublic.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_508b77be9f08a5ca).

- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L44023)

  H5Tcommit1() commits the transient datatype (not immutable) to a file, turning it into a named datatype.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcommit1(loc_id := input_loc_id; name := input_name; type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tdeprec.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L79) · [H5Tpublic.h:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_144b479d3b59a469).

- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L42571)

  H5Tcommit2() saves a transient datatype as an immutable committed datatype in a file. The datatype specified by `dtype_id` is committed to the file with the name name at the location specified by `loc_id` and with the datatype creation and access property lists `tcpl_id` and `tapl_id`, respectively.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcommit2(loc_id := input_loc_id; name := input_name; type_id := input_type_id; lcpl_id := input_lcpl_id; tcpl_id := input_tcpl_id; tapl_id := input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L149) · [H5Tpublic.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b3bf0e8f7a02355b).

- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L37056)

  H5Tcommit_anon() explicitly includes property lists, which provides for greater control of the creation process and of the properties of the new named datatype. H5Tcommit() always uses default properties. H5Tcommit_anon() neither provides the new named datatype's name nor links it into the HDF5 file structure; those actions must be performed separately through a call to H5Olink(), which offers greater control over linking.

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_anon(loc_id := input_loc_id; type_id := input_type_id; tcpl_id := input_tcpl_id; tapl_id := input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L292) · [H5Tpublic.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5662eefbfbafdf04).

- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L50723)

  ------------------------------------------------------------------------- Function: H5Tcommit_async

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; type_id := input_type_id; lcpl_id := input_lcpl_id; tcpl_id := input_tcpl_id; tapl_id := input_tapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L175) · [H5Tpublic.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_022f5538c7d4ba7e).

- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L37917)

  1.8.0 Fortran API was added

  **Результат:** true/false/Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcommitted(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L558) · [H5Tpublic.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_484bdc346bc87c05).

- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L40903)

  -------------------------------------------------------------------------- H5Tconvert() converts `nelmts` elements from a source datatype, specified by `src_id`, to a destination datatype, `dst_id.` The source elements are packed in `buf` and on return the destination elements will be packed in `buf.` That is, the conversion is performed in place.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tconvert(src_id := input_src_id; dst_id := input_dst_id; nelmts := input_nelmts; buf := input_buf; background := input_background; plist_id := input_plist_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3700) · [H5Tpublic.h:3035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5aab4e8865f5d8fc).

- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L37765)

  ------------------------------------------------------------------------- Function: H5Tcopy

  **Результат:** Success:    The ID of a new datatype

  Failure:    H5I_INVALID_HID

  Note:        The returned type is always transient and unlocked. If the
  TYPE_ID argument is a dataset instead of a datatype then
  this function returns a transient, modifiable datatype
  which is a copy of the dataset's datatype.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcopy(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2556) · [H5Tpublic.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_472001ced27346b9).

- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L38460)

  H5Tcreate() creates a new datatype of the specified class with the specified number of bytes. This function is used only with the following datatype classes: - #H5T_COMPOUND - #H5T_OPAQUE - #H5T_ENUM - #H5T_STRING

  **Результат:** \hid_t{datatype}

  Success:    A new type identifier.

  Failure:    Negative

  Errors:
  ARGS      BADVALUE    Invalid size.
  DATATYPE  CANTINIT    Can't create type.
  DATATYPE  CANTREGISTER    Can't register datatype ID.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcreate(type := input_type; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2515) · [H5Tpublic.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_e448afc3841faee2).

- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L36365)

  H5Tenum_create() creates a new enumeration datatype based on the specified base datatype, dtype_id, which must be an integer datatype.

  **Результат:** \hid_t{enumeration datatype}

  Success:	ID of new enumeration data type

  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tenum_create(base_id := input_base_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tenum.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L30) · [H5Tpublic.h:1798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1798)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bc7c4fba3113347).

- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L43680)

  H5Tenum_insert() inserts a new enumeration datatype member into an enumeration datatype.

  **Результат:** \herr_t

  Success:	non-negative

  Failure:	negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tenum_insert(type := input_type; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tenum.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L103) · [H5Tpublic.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2a28f77d5b4e27a5).

- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L40877)

  H5Tfind() finds a conversion function that can handle a conversion from type `src_id` to type `dst_id.` The `pcdata` argument is a pointer to a pointer to type conversion data which was created and initialized by the soft type conversion function of this path when the conversion function was installed on the path.

  **Результат:** Returns a pointer to a suitable conversion function if successful.
  Otherwise returns NULL.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tfind(src_id := input_src_id; dst_id := input_dst_id; pcdata := input_pcdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tdevelop.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L174) · [H5Tdevelop.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ef2f61dd6a89bff7).

- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L44946)

  H5Tinsert() adds another member to the compound datatype, specified type_id.

  **Результат:** \herr_t

  Success:	Non-negative, the PARENT_ID compound data
  type is modified to include a copy of the
  member type MEMBER_ID.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tinsert(parent_id := input_parent_id; name := input_name; offset := input_offset; member_id := input_member_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcompound.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L297) · [H5Tpublic.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1904eaf9327c1d2f).

- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L37890)

  ------------------------------------------------------------------------- Function: H5Tlock

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tlock(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2783) · [H5Tpublic.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b24512258d1a5d4).

- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L41624)

  H5Topen1() opens a named datatype at the location specified by loc_id and returns an identifier for the datatype. `loc_id` can be either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Результат:** \herr_t

  Success:	Object ID of the named datatype.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Topen1(loc_id := input_loc_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tdeprec.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L140) · [H5Tpublic.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_24e3dd1234dd282d).

- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L44007)

  -------------------------------------------------------------------------- H5Topen2() opens a committed datatype at the location specified by `loc_id` and returns an identifier for the datatype. \p loc_id is either a file or group identifier. The identifier should eventually be closed by calling H5Tclose() to release resources.

  **Результат:** \hid_t{datatype}

  Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Topen2(loc_id := input_loc_id; name := input_name; tapl_id := input_tapl_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L667) · [H5Tpublic.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d15abcf0ce33dd57).

- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L49912)

  ------------------------------------------------------------------------- Function: H5Topen_async

  **Результат:** Success:    Object ID of the named datatype

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Topen_async(app_file := input_app_file; app_func := input_app_func; app_line := input_app_line; loc_id := input_loc_id; name := input_name; tapl_id := input_tapl_id; es_id := input_es_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L694) · [H5Tpublic.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_63cd2072268c256e).

- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L37898)

  ------------------------------------------------------------------------- Function: H5Tpack

  **Результат:** Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tpack(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcompound.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L346) · [H5Tpublic.h:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1780)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f0b4ffc4b1f51a1f).

- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L38485)

  H5Tregister() registers a hard or soft conversion function for a datatype conversion path. The parameter `pers` indicates whether a conversion function is hard (#H5T_PERS_HARD) or soft (#H5T_PERS_SOFT). User-defined functions employing compiler casting are designated as \Emph{hard}; other user-defined conversion functions registered with the HDF5 library (with H5Tregister() ) are designated as \Emph{soft}. The HDF5 library also has its own hard and soft conversion functions.

  **Результат:** \herr_t

  Non-negative on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tregister(pers := input_pers; name := input_name; src_id := input_src_id; dst_id := input_dst_id; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3442) · [H5Tdevelop.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b068f060dfbf4898).

- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L38499)

  H5Tunregister() removes a conversion function matching criteria such as soft or hard conversion, source and destination types, and the conversion function.

  **Результат:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tunregister(pers := input_pers; name := input_name; src_id := input_src_id; dst_id := input_dst_id; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3586) · [H5Tdevelop.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f418269c2e6bc7cc).

- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L36373)

  ------------------------------------------------------------------------- Function: H5Tvlen_create

  **Результат:** Success:    ID of new VL datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tvlen_create(base_id := input_base_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tvlen.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tvlen.c#L127) · [H5Tpublic.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1463ac2e3791495a).

### Размер, состав и свойства типа

| Аргументы | Назначение и использование |
| --- | --- |
| `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `membno`, `name`, `value`, `dims`, `type1_id`, `type2_id` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L37615)

  ------------------------------------------------------------------------- Function: H5Tcompiler_conv

  **Результат:** true:           hard conversion.
  false:          soft conversion.
  FAIL:           failed.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcompiler_conv(src_id := input_src_id; dst_id := input_dst_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3665) · [H5Tdevelop.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4f03f74fe27735cf).

- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L36385)

  ------------------------------------------------------------------------- Function: H5Tcomplex_create

  **Результат:** Success:    ID of new complex number datatype
  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tcomplex_create(base_type_id := input_base_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcomplex.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcomplex.c#L64) · [H5Tpublic.h:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_35547b0743645c3b).

- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L38198)

  H5Tdecode1() Given an object description of datatype in binary in a buffer, H5Tdecode() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Результат:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tdecode1(buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tdeprec.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L193) · [H5Tpublic.h:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8e31ee69049adc3f).

- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L51441)

  H5Tdecode2() Given an object description of datatype in binary in a buffer, H5Tdecode2() reconstructs the HDF5 datatype object and returns a new object handle for it. The binary description of the object is encoded by H5Tencode(). User is responsible for passing in the right buffer.

  **Результат:** \hid_t{datatype}

  Success:    datatype ID(non-negative)

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tdecode2(buf := input_buf; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3833) · [H5Tpublic.h:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_48c6cf05e3aa95a9).

- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L39353)

  H5Tdetect_class() determines whether the datatype specified in type_id contains any datatypes of the datatype class specified in `dtype_class.`

  **Результат:** \htri_t

  true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tdetect_class(type_id := input_type_id; cls := input_cls)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2884) · [H5Tpublic.h:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9c93efa6b341fa86).

- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L45431)

  H5Tencode() Given datatype identifier, H5Tencode() converts a datatype description into binary form in a buffer. Using this binary form in the buffer, a datatype object can be reconstructed using H5Tdecode() to return a new object handle (`hid_t`) for this datatype.

  **Результат:** \herr_t

  Success:    non-negative

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tencode(obj_id := input_obj_id; buf := input_buf; nalloc := input_nalloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3799) · [H5Tpublic.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_358340569b5b59ae).

- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L45166)

  H5Tenum_nameof() finds the symbol name that corresponds to the specified `value` of the enumeration datatype `type.`

  **Результат:** Returns a non-negative value if successful. Otherwise returns a
  negative value

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tenum_nameof(type := input_type; value := input_value; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:1851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1851) · [H5Tpublic.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_092b29263296fde0).

- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L44700)

  H5Tenum_valueof() finds the value that corresponds to the specified name of the enumeration datatype `dtype_id.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tenum_valueof(type := input_type; name := input_name; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:1877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1877) · [H5Tpublic.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3a391dfc89a81932).

- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L37751)

  ------------------------------------------------------------------------- Function: H5Tequal

  **Результат:** Success:    true if equal, false if unequal

  Failure:    Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tequal(type1_id := input_type1_id; type2_id := input_type2_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2751) · [H5Tpublic.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_4a13052c6caa1711).

- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L37882)

  type_id to be immediately flushed to disk without removing the data from the cache.

  **Результат:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tflush(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L808) · [H5Tpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_c20a3a088079b14d).

- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L41290)

  H5Tget_array_dims1() returns the sizes of the dimensions and the dimension permutations of the specified array datatype object.

  **Результат:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise, returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims1(type_id := input_type_id; dims := input_dims; perm := input_perm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:3267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3267) · [H5Tpublic.h:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_cb4dacd1105d9076).

- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L41251)

  H5Tget_array_dims2() returns the sizes of the dimensions of the specified array datatype object in the array `dims.`

  **Результат:** Returns the non-negative number of dimensions of the array type
  if successful; otherwise returns a negative value.

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims2(type_id := input_type_id; dims := input_dims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1986) · [H5Tpublic.h:2003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5c0ae1644858d651).

- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L37938)

  ------------------------------------------------------------------------- Function: H5Tget_array_ndims

  **Результат:** Success:	Number of dimensions of the array datatype
  Failure:	Negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_ndims(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tarray.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tarray.c#L175) · [H5Tpublic.h:1969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bc115e02a1c53842).

- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L37786)

  this H5T_class_t_snip

  **Результат:** Success:    One of the non-negative datatype class constants.

  Failure:    H5T_NO_CLASS (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_class(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2819) · [H5Tpublic.h:2102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b6feeda551dfd02).

- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L37774)

  ------------------------------------------------------------------------- Function: H5Tget_create_plist

  **Результат:** Success:    ID for a copy of the datatype creation
  property list.  The property list ID should be
  released by calling H5Pclose().

  Failure:    H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_create_plist(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L741) · [H5Tpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_edbce227a796797a).

- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L37798)

  ------------------------------------------------------------------------- Function: H5Tget_cset

  **Результат:** Success:	The character set of a string type.

  Failure:	H5T_CSET_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_cset(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcset.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L25) · [H5Tpublic.h:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_10146c137cd71b0c).

- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L37965)

  ------------------------------------------------------------------------- Function: H5Tget_ebias

  **Результат:** Success:	The bias

  Failure:	0

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_ebias(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L133) · [H5Tpublic.h:2318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_85efabddef1e9438).

- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L47738)

  H5Tget_fields() retrieves information about the locations of the various bit fields of a floating point datatype. The field positions are bit positions in the significant region of the datatype. Bits are numbered with the least significant bit number zero. Any (or even all) of the arguments can be null pointers.

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_fields(type_id := input_type_id; spos := input_spos; epos := input_epos; esize := input_esize; mpos := input_mpos; msize := input_msize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:2293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2293) · [H5Tpublic.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_25a830f5de3c555a).

- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L37838)

  this H5T_pad_t_snip

  **Результат:** Success:	The internal padding type.

  Failure:	H5T_PAD_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_inpad(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L273) · [H5Tpublic.h:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5f61c220dbce8d78).

- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L48941)

  Given a compound datatype, `dtype_id`, H5Tget_member_class() returns the datatype class of the member specified by `member_no.`

  **Результат:** Returns the datatype class, a non-negative value, if successful;
  otherwise returns a negative value.

  Success: Non-negative

  Failure: H5T_NO_CLASS

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_class(type_id := input_type_id; membno := input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcompound.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L131) · [H5Tpublic.h:2482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_a04afbc51d55cdff).

- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L41805)

  H5Tget_member_index() retrieves the index of a field of a compound datatype or an element of an enumeration datatype.

  **Результат:** \herr_t

  Success:        index of the member if exists.
  Failure:        -1.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_index(type_id := input_type_id; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfields.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L185) · [H5Tpublic.h:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9bf51447be4ce741).

- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L48957)

  H5Tget_member_name() retrieves the name of a field of a compound datatype or an element of an enumeration datatype.

  **Результат:** Returns a valid pointer to a string allocated with malloc() if
  successful; otherwise returns NULL.

  Success:	Ptr to a string allocated with malloc().  The
  caller is responsible for freeing the string.

  Failure:	NULL

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_name(type_id := input_type_id; membno := input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfields.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L94) · [H5Tpublic.h:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2409)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_7935e1bc00c68861).

- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L48973)

  H5Tget_member_offset() retrieves the byte offset of the beginning of a field within a compound datatype with respect to the beginning of the compound datatype datum.

  **Результат:** Returns the byte offset of the field if successful; otherwise
  returns 0 (zero).

  Success:	Byte offset.

  Failure:	Zero. Zero is a valid offset, but this
  function will fail only if a call to
  H5Tget_member_dims() fails with the same
  arguments.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_offset(type_id := input_type_id; membno := input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcompound.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L68) · [H5Tpublic.h:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_bda2dd8fda275ad5).

- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L48925)

  H5Tget_member_type() returns the datatype of the specified member. The caller should invoke H5Tclose() to release resources associated with the type.

  **Результат:** Returns the identifier of a copy of the datatype of the field if
  successful; otherwise returns a negative value.

  Success:	An OID of a copy of the member datatype;
  modifying the returned datatype does not
  modify the member type.

  Failure:	H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_type(type_id := input_type_id; membno := input_membno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcompound.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L165) · [H5Tpublic.h:2503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_2b53131081b34ca8).

- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L49150)

  H5Tget_member_value() returns the value of the enumeration datatype member `member_no.`

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_value(type_id := input_type_id; membno := input_membno; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:2524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2524) · [H5Tpublic.h:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_9075d49807c4f6fd).

- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L39416)

  H5Tget_native_type() returns the equivalent native datatype identifier for the datatype specified by `type_id.`

  **Результат:** \hid_t{native datatype}

  Success:        Returns the native data type if successful.

  Failure:        negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_native_type(type_id := input_type_id; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tnative.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tnative.c#L38) · [H5Tpublic.h:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2592)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b01036661505c623).

- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L37946)

  ------------------------------------------------------------------------- Function: H5Tget_nmembers

  **Результат:** Success:	Number of members defined in the datatype.

  Failure:	Negative

  Errors:

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_nmembers(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfields.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L26) · [H5Tpublic.h:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_b1176765c8b6a925).

- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L37810)

  ------------------------------------------------------------------------- Function: H5Tget_norm

  **Результат:** Success:	Normalization ID

  Failure:	H5T_NORM_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_norm(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfloat.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L201) · [H5Tpublic.h:2351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_5e85b3995bb4d8af).

- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L37954)

  ------------------------------------------------------------------------- Function: H5Tget_offset

  **Результат:** Success:	The offset (non-negative)
  Failure:	Negative

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [H5Toffset.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L28) · [H5Tpublic.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_1440fa20857b55e4).

- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L37826)

  this H5T_order_t_snip Members of a compound datatype need not have the same byte order. If members of a compound datatype have more than one of little endian, big endian, or VAX byte order, H5Tget_order() will return #H5T_ORDER_MIXED for the compound datatype. A byte order of #H5T_ORDER_NONE will, however, be ignored; for example, if one or more members of a compound datatype have byte order #H5T_ORDER_NONE but all other members have byte order #H5T_ORDER_LE, H5Tget_order() will return #H5T_ORDER_LE for the compound datatype.

  **Результат:** Success:	A byte order constant.  If the type is compound
  and its members have mixed orders, this function
  returns H5T_ORDER_MIXED.
  Failure:	H5T_ORDER_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_order(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Torder.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L65) · [H5Tpublic.h:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_13854c1dd2f42d39).

- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L46359)

  H5Tget_pad() retrieves the padding type of the least and most-significant bit padding. Valid padding types are: this H5T_pad_t_snip

  **Результат:** \herr_t

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_pad(type_id := input_type_id; lsb := input_lsb; msb := input_msb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tpublic.h:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2257) · [H5Tpublic.h:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_53a9abaa45f079b4).

- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L37973)

  ------------------------------------------------------------------------- Function: H5Tget_precision

  **Результат:** Success:	Number of significant bits

  Failure:	0 (all atomic types have at least one
  significant bit)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_precision(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tprecis.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L28) · [H5Tpublic.h:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d9f6b71d4198459e).

- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L37850)

  this H5T_sign_t_snip

  **Результат:** Success:    The sign type.
  Failure:    H5T_SGN_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_sign(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tfixed.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L25) · [H5Tpublic.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_f3f9ed39c2c1cdee).

- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L37985)

  For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes. For variable-length string datatypes the returned value is the size of the pointer to the actual string, or `sizeof`(\c char `*`). This function does not return the size of actual variable-length string data. For variable-length sequence datatypes (see H5Tvlen_create()), the returned value is the size of the `hvl_t` struct, or \c sizeof(`hvl_t`). The `hvl_t` struct contains a pointer to the actual data and a size value. This function does not return the size of actual variable-length sequence data.

  **Результат:** Success:    Size of the datatype in bytes.     The size of
  datatype is the size of an instance of that
  datatype.

  Failure:    0 (valid datatypes are never zero size)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_size(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3038) · [H5Tpublic.h:2153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_95c876bbc59e84bd).

- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L37862)

  ------------------------------------------------------------------------- Function: H5Tget_strpad

  **Результат:** Success:	The character set of a string type.

  Failure:	H5T_STR_ERROR (Negative)

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_strpad(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tstrpad.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L25) · [H5Tpublic.h:2371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_20bba8a22f95efda).

- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L37737)

  type_id is derived. In the case of an enumeration type, the return value is an integer type.

  **Результат:** Success:    Type ID for base datatype.

  Failure:    negative

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_super(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3123) · [H5Tpublic.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_8acd4fee6ada67e7).

- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L37997)

  type.

  **Результат:** A pointer to an allocated string. The caller should free
  the string. NULL is returned for errors.

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tget_tag(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Topaque.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L65) · [H5Tpublic.h:2059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_ca27e6028bfa70e0).

- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L37926)

  a positive value if the specified datatype is a variable-length string 0 if the specified datatype is not a variable-length string a negative value when the function fails

  **Результат:** true (1) or false (0) on success/Negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Tis_variable_str(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:2992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2992) · [H5Tpublic.h:2569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2569)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_be2e41bb736999dc).

- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L40380)

  H5Treclaim() reclaims memory buffers created to store VL datatypes. It only frees the variable length data in the selection defined in the dataspace specified by `space_id.` The dataset transfer property list `plist_id` is required to find the correct allocation and/or free methods for the variable-length data in the buffer.

  **Результат:** \herr_t

  Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Treclaim(type_id := input_type_id; space_id := input_space_id; plist_id := input_plist_id; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5T.c:3752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3752) · [H5Tpublic.h:3079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_d3945f9c857017e3).

- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L37906)

  ------------------------------------------------------------------------- Function: H5Trefresh

  **Результат:** Non-negative on success, negative on failure

  -------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\hdf5\hdf5\H5Trefresh(type_id := input_type_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [H5Tcommit.c:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L851) · [H5Tpublic.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_540f73d2656ec759).

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
