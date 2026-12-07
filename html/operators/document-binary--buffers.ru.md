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

  Устаревшая function; вместо этого используйте UsefulBuf_Unconst()

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufC_Unconst(UBC := input_UBC)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L696) · [UsefulBuf.h:697](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dfdf32dc9e30824c).

- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8023)

  Скопируйте `double` в `uint64_t.`.

  **Результат:** `uint64_t` с bit double.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(d := input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:728](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L728) · [UsefulBuf.h:739](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b715c57f13a7bf5).

- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8036)

  Скопируйте `float` в `uint32_t.`.

  **Результат:** `uint32_t` с bit float.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(f := input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L714) · [UsefulBuf.h:725](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e16f6e2fe5fb164a).

- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L7997)

  Скопируйте `uint32_t` в `float.`.

  **Результат:** Значение в формате `float.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(u32 := input_u32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L742) · [UsefulBuf.h:753](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea9a170f317f4156).

- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L8010)

  Скопируйте `uint64_t` в `double.`.

  **Результат:** Значение в формате `double.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(u64 := input_u64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:756](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L756) · [UsefulBuf.h:767](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd6d3460d6c03efb).

- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L7939)

  Сравните один `UsefulBufC` с другим.

  **Результат:** 0, положительное или отрицательное значение.

  Возвращает отрицательное значение, если `UB1` меньше, чем `UB2.` `UB1` , меньше, чем `UB2`, если он короче или первый byte, который не совпадает, меньше.

  Возвращает 0, если входные данные одинаковы.

  Возвращает положительное значение, если `UB2` меньше `UB1.`.

  Значение имеет только то, что результат будет положительным, отрицательным или 0. (Это не возвращает разницу между первым несовпадающим byte, например `memcmp`() ).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Compare(UB1 := input_UB1; UB2 := input_UB2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:92](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L92) · [UsefulBuf.h:606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c2ae643063f79042).

- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L7972)

  Преобразуйте неконстантный `UsefulBuf` в константный `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Const(UB := input_UB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:405](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L405) · [UsefulBuf.h:412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9bccb28bb47a3268).

- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8103)

  Скопируйте один `UsefulBuf` в другой.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается, если `Src.len` больше, чем `Dest.len.`.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату `NULLUsefulBufC`, если они @c NULL или недействительны.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Copy(Dest := input_Dest; Src := input_Src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L526) · [UsefulBuf.h:543](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c8e093749f219639).

- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8176)

  Скопируйте один `UsefulBuf` в другой со offset.

  **Результат:** pointer и длина копии или `NULLUsefulBufC`.

  Это не удается и возвращает `NULLUsefulBufC`, если размер `offset` превышает размер `Dest.`.

  Это не удается и возвращает `NULLUsefulBufC`, если длина `Src` плюс `uOffset` больше длины `Dest.`.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  Предполагается, что в `Dest` есть действительные данные до @c uOffset. Возвращенный `UsefulBufC` начинается с начала @c Dest и переходит к `Src.len` @c + `uOffset.`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyOffset(Dest := input_Dest; uOffset := input_uOffset; Src := input_Src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:73](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L73) · [UsefulBuf.h:502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3352a2a4d7e95321).

- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8121)

  Скопируйте pointer в `UsefulBuf`.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается и возвращает `NULLUsefulBufC`, если `uLen` больше, чем `pDest`->len.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату 1, если они `NULL` или недействительны.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyPtr(Dest := input_Dest; ptr := input_ptr; uLen := input_uLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:558](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L558) · [UsefulBuf.h:574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f9d7b8469ffcbd8).

- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L7896)

  Найдите один `UsefulBufC` в другом.

  **Результат:** Позиция найденных byte или `SIZE_MAX`, если не найден.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_FindBytes(BytesToSearch := input_BytesToSearch; BytesToFind := input_BytesToFind)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:134](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L134) · [UsefulBuf.h:650](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e430ef57d7f276).

- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L7984)

  Преобразуйте string, завершающуюся NULL, в `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_FromSZ(szString := input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:487](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L487) · [UsefulBuf.h:499](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b643648dbec04c9d).

- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8064)

  Возвращает усечение `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является главой UB.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Head(UB := input_UB; uAmount := input_uAmount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L579) · [UsefulBuf.h:587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92847b32252a79db).

- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8087)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_OffsetToPointer(UB := input_UB; uOffset := input_uOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L672) · [UsefulBuf.h:680](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_76db48a509829d46).

- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8050)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_PointerToOffset(UB := input_UB; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:661](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L661) · [UsefulBuf.h:669](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_725fdb1a84fd8a09).

- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8135)

  Установите для всех byte в `UsefulBuf` значение, например 0.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Set(pDest := input_pDest; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L546) · [UsefulBuf.h:555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e760c14a9b7c179).

- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8074)

  Возвращает byte с конца `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является хвостом `UB` или `NULLUsefulBufC`, если `uAmount` больше, чем длина `UsefulBufC`.

  Если `UB.ptr` — это `NULL`, но `UB.len` не равен нулю, то результатом будет `UsefulBufC` с `NULL` `ptr`  и `len` с длиной хвоста.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Tail(UB := input_UB; uAmount := input_uAmount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:590](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L590) · [UsefulBuf.h:603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd2e1d39eaa3fdf9).

- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L7960)

  Преобразуйте константный `UsefulBufC` в неконстантный `UsefulBuf`.

  **Результат:** Неконстантная структура `UsefulBuf`.

  Использование этого не является необходимым для предполагаемого режима использования @ref UsefulBufC и `UsefulBuf`.  В этом режиме `UsefulBuf` создается для описания buffer, в который не было помещено никаких данных. Затем в него помещаются данные.  Затем создается `UsefulBufC` для описания части с данными в ней. Это происходит от неконстантного к константному, поэтому эта function не нужна.

  Если предупреждение -Wcast-qual включено, эту function можно использовать, чтобы избежать этого предупреждения.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulBuf_Unconst(UBC := input_UBC)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:415](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L415) · [UsefulBuf.h:432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_69cbcf69bbae1829).

- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L12763)

  Копирует действительные данные в предоставленный buffer.

  **Результат:** pointer и длина скопированных данных или `NULLUsefulBufC`, если они не помещаются в buffer `Dest` или было введено состояние ошибки.

  Это то же самое, что и UsefulOutBuf_OutUBuf(), за исключением того, что данные копируются в `Dest.`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_CopyOut(pUOutBuf := input_pUOutBuf; Dest := input_Dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L402) · [UsefulBuf.h:1379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d6ac398d215cb9).

### Память и вспомогательные буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `uLen`, `UB`, `Storage` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `s1`, `s2` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track хранит незавершённые контейнеры MessagePack; type/count описывают ожидаемое содержимое, cancel выбирает отмену при завершении. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L12676)

  Проверьте, есть ли неизрасходованные byte.

  **Результат:** 1, если после курсора доступны byte `uLen`, и 0, если нет.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesAvailable(pUInBuf := input_pUInBuf; uLen := input_uLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1527](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1527) · [UsefulBuf.h:1535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1535)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8aa3c2ed845bd439).

- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L13505)

  Возвращает количество byte от курсора до конца buffer (неизрасходованные byte).

  **Результат:** Количество неизрасходованных byte или 0 в случае ошибки.

  Возвращает 0, если курсор недействителен или поврежден

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf := input_pUInBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1513](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1513) · [UsefulBuf.h:1524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1524)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ff3f3cbafe681ee).

- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12648)

  Перед использованием инициализируйте structure `UsefulInputBuf`.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Init(pUInBuf := input_pUInBuf; UB := input_UB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1477](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1477) · [UsefulBuf.h:1483](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1483)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_090b7ece90da8e86).

- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L12735)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_OffsetToPointer(pUInBuf := input_pUInBuf; uOffset := input_uOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1549](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1549) · [UsefulBuf.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_295e955ec2ea11c5).

- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L12662)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_PointerToOffset(pUInBuf := input_pUInBuf; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1538) · [UsefulBuf.h:1546](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1546)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f66f3cde0c13c06d).

- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L12748)

  Устанавливает текущую позицию во input buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Seek(pUInBuf := input_pUInBuf; uPos := input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1498) · [UsefulBuf.h:1510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1510)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c0917e9544d7865).

- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L12692)

  Изменяет длину input buffer (используйте с осторожностью).

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_SetBufferLength(pUInBuf := input_pUInBuf; uNewLen := input_uNewLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1742](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1742) · [UsefulBuf.h:1764](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1764)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_95c7ba6872b8f74d).

- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L13520)

  Возвращает текущую позицию во input buffer.

  **Результат:** integer положение курсора.

  Позиция, из которой будут возвращены следующие byte.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Tell(pUInBuf := input_pUInBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1486) · [UsefulBuf.h:1495](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_417b88f3c419c22d).

- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12777)

  Инициализируйте и предоставьте фактический output buffer.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Init(pUOutBuf := input_pUOutBuf; Storage := input_Storage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L157) · [UsefulBuf.h:879](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_06369861423ea7f4).

- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L13557)

  Возвращает результирующие действительные данные в UsefulOutBuf.

  **Результат:** Действительные данные в `UsefulOutBuf` или

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_OutUBuf(pUOutBuf := input_pUOutBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:384](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L384) · [UsefulBuf.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_810db30a2202313c).

- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L13619)

  Сбросьте `UsefulOutBuf` для повторного использования.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Reset(pUOutBuf := input_pUOutBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:909](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L909) · [UsefulBuf.h:922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L922)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cd1f87281ac2aeb8).

- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L13546)

  Получите buffer хранения, переданный в UsefulOutBuf_Init().

  **Результат:** buffer хранения вывода передается в UsefulOutBuf_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в UsefulOutBuf_Init().

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(pUOutBuf := input_pUOutBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1411](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1411) · [UsefulBuf.h:1422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1422)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a331a9f0c70b06c).

- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L13608)

  Возвращает количество неиспользованных byte, использованных в output buffer.

  **Результат:** Количество неиспользуемых byte или ноль.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RoomLeft(pUOutBuf := input_pUOutBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1272) · [UsefulBuf.h:1283](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c47d7af4008f724).

- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L12847)

  Возвращает подстроку выходных данных.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_SubString(pUOutBuf := input_pUOutBuf; uStart := input_uStart; uLen := input_uLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.c:417](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L417) · [UsefulBuf.h:1395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51f10a6b22e2793d).

- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13083)

  Возвращает 1, если некоторое количество byte помещается в `UsefulOutBuf`.

  **Результат:** 1, если byte `uLen` подходят, 0 — если нет.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова:**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_WillItFit(pUOutBuf := input_pUOutBuf; uLen := input_uLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [UsefulBuf.h:1286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1286) · [UsefulBuf.h:1298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03a3139762255a69).

- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3284)

  Если у нас нет этих function stdlib, нам нужно определить их самостоятельно. В любом случае мы даем им имена в нижнем регистре, чтобы сделать код немного удобнее.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memcmp(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.c:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L139) · [mpack-platform.h:1744](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1744)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f3c487420302135).

- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L3298)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memcpy(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:1756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1756)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c28efe8fadb386c2).

- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3703)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memmove(s1 := input_s1; s2 := input_s2; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:1762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1762)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2fcbb0bef9570f2f).

- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3717)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_memset(s := input_s; c := input_c; n := input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:1768](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1768)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_be280d428c24c804).

- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3731)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_realloc(old_ptr := input_old_ptr; used_size := input_used_size; new_size := input_new_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:1822](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_64891af5a8ecc44f).

- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2643)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_strlen(s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-platform.h:1774](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7c2f294203b31359).

- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4968)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_bytes(track := input_track; read := input_read; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d0cb2a3da6325197).

- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6364)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_check_empty(track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1148](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ef1a84815bd8789d).

- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4937)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_destroy(track := input_track; cancel := input_cancel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b59c1ad5c7ee956e).

- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4948)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_element(track := input_track; read := input_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6cbd3aa6c8fd97ca).

- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6369)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_grow(track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_366c92f569ac4c7e).

- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6376)

  кажется разумным числом. мы растем за счет удвоения, и его длина должна быть равна максимальной глубине сообщения.

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_init(track := input_track)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.c:362](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L362) · [mpack-common.h:1138](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_08a69a416692ac63).

- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4987)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_pop(track := input_track; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1142](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_459b045256e82eab).

- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4993)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_pop_builder(track := input_track; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1143](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6bccdaa52911a72f).

- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L5014)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_push(track := input_track; type := input_type; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d6ad49a0c43b82f4).

- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L5000)

  TODO дедупликация этого

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_push_builder(track := input_track; type := input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.c:412](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L412) · [mpack-common.h:1141](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d5d14000b42250bf).

- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4975)

  **Форма вызова:**

  ```lm2
  document\binary\mpack\mpack_track_str_bytes_all(track := input_track; read := input_read; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpack-common.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dae94e1509d9dc7f).

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
