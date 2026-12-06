# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2466) | Чтение и запись MessagePack, теги и деревья. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L7817) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |

<a id="purpose-buffers"></a>
## Байтовые буферы

Буфер описывается адресом и длиной; срез меняет доступный диапазон. Операции UsefulBuf копируют и сравнивают байты, а функции загрузки и сохранения чисел учитывают порядок байтов формата.

### Диапазоны, срезы и копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `UB`, `Dest`, `UBC`, `Src`, `UB1`, `UB2`, `pDest`, `ptr` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uAmount` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `BytesToSearch`, `BytesToFind`, `szString`, `value`, `d`, `f`, `u32`, `u64` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L7949)

  Deprecated function; use UsefulBuf_Unconst() instead

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufC_Unconst(UBC := input_UBC)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L696) · [UsefulBuf.h:697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_dfdf32dc9e30824c).

- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8023)

  Copy a `double` to a `uint64_t.`

  **Результат:** A `uint64_t` with the double bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:728](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L728) · [UsefulBuf.h:739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4b715c57f13a7bf5).

- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8036)

  Copy a `float` to a `uint32_t.`

  **Результат:** A `uint32_t` with the float bits.

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L714) · [UsefulBuf.h:725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e16f6e2fe5fb164a).

- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L7997)

  Copy a `uint32_t` to a `float.`

  **Результат:** The value as a `float.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(u32 := input_u32)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L742) · [UsefulBuf.h:753](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ea9a170f317f4156).

- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L8010)

  Copy a `uint64_t` to a `double.`

  **Результат:** The value as a `double.`

  Convenience function to avoid type punning, compiler warnings and
  such. The optimizer usually reduces this to a simple assignment.  This
  is a crusty corner of C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(u64 := input_u64)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:756](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L756) · [UsefulBuf.h:767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd6d3460d6c03efb).

- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L7939)

  Compare one `UsefulBufC` to another.

  **Результат:** 0, positive or negative value.

  Returns a negative value if `UB1` if is less than `UB2.` `UB1` is
  less than `UB2` if it is shorter or the first byte that is not the
  same is less.

  Returns 0 if the inputs are the same.

  Returns a positive value if `UB2` is less than `UB1.`

  All that is of significance is that the result is positive, negative
  or 0. (This doesn't return the difference between the first
  non-matching byte like `memcmp`() ).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Compare(UB1 := input_UB1; UB2 := input_UB2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:92](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L92) · [UsefulBuf.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c2ae643063f79042).

- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L7972)

  Convert a non-const `UsefulBuf` to a const `UsefulBufC`.

  **Результат:** A `UsefulBufC` struct.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Const(UB := input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:405](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L405) · [UsefulBuf.h:412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_9bccb28bb47a3268).

- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8103)

  Copy one `UsefulBuf` into another.

  **Результат:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails if `Src.len` is greater than `Dest.len.`

  Note that like `memcpy`(), the pointers are not checked and this
  will crash rather than return `NULLUsefulBufC` if they are @c
  NULL or invalid.

  The results are undefined if `Dest` and `Src` overlap.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Copy(Dest := input_Dest; Src := input_Src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L526) · [UsefulBuf.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c8e093749f219639).

- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8176)

  Copy one `UsefulBuf` into another at an offset.

  **Результат:** Pointer and length of the copy or `NULLUsefulBufC`.

  This fails and returns `NULLUsefulBufC` if `offset` is beyond the
  size of `Dest.`

  This fails and returns `NULLUsefulBufC` if the `Src` length
  plus `uOffset` is greater than the length of `Dest.`

  The results are undefined if `Dest` and `Src` overlap.

  This assumes that there is valid data in `Dest` up to @c
  uOffset. The `UsefulBufC` returned starts at the beginning of @c
  Dest and goes to `Src.len` @c + `uOffset.`

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyOffset(Dest := input_Dest; uOffset := input_uOffset; Src := input_Src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:73](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L73) · [UsefulBuf.h:502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_3352a2a4d7e95321).

- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8121)

  Copy a pointer into a `UsefulBuf`.

  **Результат:** Filled in `UsefulBufC` on success, `NULLUsefulBufC`
  on failure.

  This fails and returns `NULLUsefulBufC` if `uLen` is greater
  than `pDest`->len.

  Note that like `memcpy`(), the pointers are not checked and this
  will crash, rather than return 1 if they are `NULL` or invalid.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyPtr(Dest := input_Dest; ptr := input_ptr; uLen := input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:558](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L558) · [UsefulBuf.h:574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1f9d7b8469ffcbd8).

- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L7896)

  Find one `UsefulBufC` in another.

  **Результат:** Position of found bytes or `SIZE_MAX` if not found.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_FindBytes(BytesToSearch := input_BytesToSearch; BytesToFind := input_BytesToFind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:134](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L134) · [UsefulBuf.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_23e430ef57d7f276).

- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L7984)

  Convert a NULL-terminated string to a `UsefulBufC`.

  **Результат:** A `UsefulBufC` struct.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_FromSZ(szString := input_szString)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:487](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L487) · [UsefulBuf.h:499](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_b643648dbec04c9d).

- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8064)

  Returns a truncation of a `UsefulBufC`.

  **Результат:** A `UsefulBufC` that is the head of UB.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Head(UB := input_UB; uAmount := input_uAmount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L579) · [UsefulBuf.h:587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_92847b32252a79db).

- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8087)

  Convert an offset to a pointer with bounds checking.

  **Результат:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_OffsetToPointer(UB := input_UB; uOffset := input_uOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L672) · [UsefulBuf.h:680](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_76db48a509829d46).

- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8050)

  Convert a pointer to an offset with bounds checking.

  **Результат:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_PointerToOffset(UB := input_UB; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:661](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L661) · [UsefulBuf.h:669](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_725fdb1a84fd8a09).

- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8135)

  Set all bytes in a `UsefulBuf` to a value, for example to 0.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Set(pDest := input_pDest; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L546) · [UsefulBuf.h:555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4e760c14a9b7c179).

- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8074)

  Returns bytes from the end of a `UsefulBufC`.

  **Результат:** A `UsefulBufC` that is the tail of `UB` or `NULLUsefulBufC`
  if `uAmount` is greater than the length of the `UsefulBufC`.

  If `UB.ptr` is `NULL`, but `UB.len` is not zero, then the result will
  be a `UsefulBufC` with a `NULL` `ptr` and `len` with the length
  of the tail.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Tail(UB := input_UB; uAmount := input_uAmount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:590](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L590) · [UsefulBuf.h:603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_bd2e1d39eaa3fdf9).

- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L7960)

  Convert a const `UsefulBufC` to a non-const `UsefulBuf`.

  **Результат:** A non-const `UsefulBuf` struct.

  Use of this is not necessary for the intended use mode of @ref
  UsefulBufC and `UsefulBuf`.  In that mode, the `UsefulBuf` is
  created to describe a buffer that has not had any data put in
  it. Then the data is put in it.  Then a `UsefulBufC` is create
  to describe the part with the data in it. This goes from non-const
  to const, so this function is not needed.

  If the -Wcast-qual warning is enabled, this function can be used to
  avoid that warning.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Unconst(UBC := input_UBC)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L415) · [UsefulBuf.h:432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_69cbcf69bbae1829).

- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L12763)

  Copies the valid data into a supplied buffer

  **Результат:** Pointer and length of copied data or `NULLUsefulBufC`
  if it will not fit in the `Dest` buffer or the error
  state was entered.

  This is the same as UsefulOutBuf_OutUBuf() except it copies the
  data to `Dest.`

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_CopyOut(pUOutBuf := input_pUOutBuf; Dest := input_Dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L402) · [UsefulBuf.h:1379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d9d6ac398d215cb9).

### Память и вспомогательные буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `uLen`, `UB`, `Storage` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `s1`, `s2` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track хранит незавершённые контейнеры MessagePack; type/count описывают ожидаемое содержимое, cancel выбирает отмену при завершении. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L12676)

  Check if there are unconsumed bytes.

  **Результат:** 1 if `uLen` bytes are available after the cursor, and 0 if not.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesAvailable(pUInBuf := input_pUInBuf; uLen := input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1527) · [UsefulBuf.h:1535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_8aa3c2ed845bd439).

- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L13505)

  Returns the number of bytes from the cursor to the end of the buffer, the unconsumed bytes.

  **Результат:** Number of bytes unconsumed or 0 on error.

  Returns 0 if the cursor is invalid or corruption of the

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1513) · [UsefulBuf.h:1524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_1ff3f3cbafe681ee).

- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12648)

  Initialize the `UsefulInputBuf` structure before use.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Init(pUInBuf := input_pUInBuf; UB := input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1477](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1477) · [UsefulBuf.h:1483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_090b7ece90da8e86).

- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L12735)

  Convert an offset to a pointer with bounds checking.

  **Результат:** `NULL` if `uOffset` is out of range, a pointer into the buffer if not.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_OffsetToPointer(pUInBuf := input_pUInBuf; uOffset := input_uOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1549](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1549) · [UsefulBuf.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_295e955ec2ea11c5).

- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L12662)

  Convert a pointer to an offset with bounds checking.

  **Результат:** SIZE_MAX if `p` is out of range, the byte offset if not.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_PointerToOffset(pUInBuf := input_pUInBuf; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1538) · [UsefulBuf.h:1546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_f66f3cde0c13c06d).

- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L12748)

  Sets the current position in input buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Seek(pUInBuf := input_pUInBuf; uPos := input_uPos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1498) · [UsefulBuf.h:1510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7c0917e9544d7865).

- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L12692)

  Alters the input buffer length (use with caution).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_SetBufferLength(pUInBuf := input_pUInBuf; uNewLen := input_uNewLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1742) · [UsefulBuf.h:1764](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_95c7ba6872b8f74d).

- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L13520)

  Returns current position in input buffer.

  **Результат:** Integer position of the cursor.

  The position that the next bytes will be returned from.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Tell(pUInBuf := input_pUInBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1486) · [UsefulBuf.h:1495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_417b88f3c419c22d).

- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12777)

  Initialize and supply the actual output buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Init(pUOutBuf := input_pUOutBuf; Storage := input_Storage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L157) · [UsefulBuf.h:879](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_06369861423ea7f4).

- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L13557)

  Returns the resulting valid data in a UsefulOutBuf

  **Результат:** The valid data in `UsefulOutBuf` or

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_OutUBuf(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:384](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L384) · [UsefulBuf.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_810db30a2202313c).

- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L13619)

  Reset a `UsefulOutBuf` for re use.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Reset(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:909](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L909) · [UsefulBuf.h:922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_cd1f87281ac2aeb8).

- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L13546)

  Retrieve the storage buffer passed in to UsefulOutBuf_Init().

  **Результат:** The output storage buffer passed to UsefulOutBuf_Init().

  This doesn't give any information about how much has been encoded
  or the error state. It just returns the exact `UsefulOutBuf` given
  to UsefulOutBuf_Init().

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1411](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1411) · [UsefulBuf.h:1422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_7a331a9f0c70b06c).

- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L13608)

  Returns number of bytes unused used in the output buffer.

  **Результат:** Number of unused bytes or zero.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RoomLeft(pUOutBuf := input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1272) · [UsefulBuf.h:1283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_6c47d7af4008f724).

- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L12847)

  Return a substring of the output data.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_SubString(pUOutBuf := input_pUOutBuf; uStart := input_uStart; uLen := input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.c:417](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L417) · [UsefulBuf.h:1395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_51f10a6b22e2793d).

- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13083)

  Returns 1 if some number of bytes will fit in the `UsefulOutBuf`.

  **Результат:** 1 if `uLen` bytes will fit, 0 if not.

  Because of the error handling strategy and checks in
  UsefulOutBuf_InsertUsefulBuf() it is usually not necessary to use
  this.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_WillItFit(pUOutBuf := input_pUOutBuf; uLen := input_uLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [UsefulBuf.h:1286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1286) · [UsefulBuf.h:1298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_03a3139762255a69).

- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3284)

  If we don't have these stdlib functions, we need to define them ourselves. Either way we give them a lowercase name to make the code a bit nicer.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memcmp(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.c:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L139) · [mpack-platform.h:1744](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1744)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f3c487420302135).

- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L3298)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memcpy(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:1756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c28efe8fadb386c2).

- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3703)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memmove(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:1762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1762)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2fcbb0bef9570f2f).

- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3717)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memset(s := input_s; c := input_c; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:1768](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1768)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be280d428c24c804).

- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3731)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_realloc(old_ptr := input_old_ptr; used_size := input_used_size; new_size := input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:1822](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_64891af5a8ecc44f).

- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2643)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_strlen(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-platform.h:1774](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7c2f294203b31359).

- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4968)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_bytes(track := input_track; read := input_read; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d0cb2a3da6325197).

- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6364)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_check_empty(track := input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1148](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ef1a84815bd8789d).

- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4937)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_destroy(track := input_track; cancel := input_cancel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b59c1ad5c7ee956e).

- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4948)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_element(track := input_track; read := input_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6cbd3aa6c8fd97ca).

- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6369)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_grow(track := input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_366c92f569ac4c7e).

- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6376)

  seems like a reasonable number. we grow by doubling, and it only needs to be as long as the maximum depth of the message.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_init(track := input_track)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.c:362](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L362) · [mpack-common.h:1138](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_08a69a416692ac63).

- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4987)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_pop(track := input_track; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1142](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_459b045256e82eab).

- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4993)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_pop_builder(track := input_track; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1143](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bccdaa52911a72f).

- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L5014)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_push(track := input_track; type := input_type; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ad49a0c43b82f4).

- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5000)

  TODO dedupe this

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_push_builder(track := input_track; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.c:412](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L412) · [mpack-common.h:1141](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d5d14000b42250bf).

- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4975)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_str_bytes_all(track := input_track; read := input_read; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mpack-common.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dae94e1509d9dc7f).

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
