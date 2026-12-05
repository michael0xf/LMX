# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L3146) | Чтение и запись MessagePack, теги и деревья. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L10507) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |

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

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L13957)
- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L10513) — Скопировать представление `double` в `uint64_t`.
- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L10524) — Скопировать представление `float` в `uint32_t`.
- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14791) — Скопировать представление `uint32_t` в `float`.
- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14802) — Скопировать представление `uint64_t` в `double`.
- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L13947) — Сравнить два `UsefulBufC`.
- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L13906) — Преобразовать изменяемый `UsefulBuf` в неизменяемый `UsefulBufC`.
- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L13896) — Скопировать один `UsefulBuf` в другой.
- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L10632) — Скопировать один `UsefulBuf` в другой с заданным смещением.
- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L10591) — Скопировать данные по указателю в `UsefulBuf`.
- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L13885) — Найти один `UsefulBufC` внутри другого.
- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L14780) — Преобразовать строку с завершающим нулём в `UsefulBufC`.
- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L10603) — Получить укороченный UsefulBufC.
- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L10619) — Преобразовать смещение в указатель с проверкой границ.
- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L10578) — Преобразовать указатель в смещение с проверкой границ.
- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L10655) — Заполнить все байты UsefulBuf заданным значением, например нулём.
- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L10608) — Получить байты с конца UsefulBufC.
- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L13962) — Преобразовать неизменяемый `UsefulBufC` в изменяемый `UsefulBuf`.
- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L12014) — Скопировать заполненную часть данных в заданный буфер.

### Память и вспомогательные буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `uLen`, `UB`, `Storage` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `s1`, `s2` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track хранит незавершённые контейнеры MessagePack; type/count описывают ожидаемое содержимое, cancel выбирает отмену при завершении. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13068) — Проверить наличие непрочитанных байтов.
- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14648) — Получить число непрочитанных байтов от курсора до конца буфера.
- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12003) — Инициализировать структуру UsefulInputBuf перед использованием.
- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13106) — Преобразовать смещение в указатель с проверкой границ.
- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L14709) — Преобразовать указатель в смещение с проверкой границ.
- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13117) — Задать текущую позицию во входном буфере.
- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13079) — Изменить длину входного буфера.
- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14698) — Получить текущую позицию во входном буфере.
- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L12036) — Инициализировать запись и задать выходной буфер.
- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14744) — Получить записанные данные из UsefulOutBuf.
- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14749) — Сбросить UsefulOutBuf для повторного использования.
- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14754) — Получить буфер, переданный в UsefulOutBuf_Init().
- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14759) — Получить число неиспользованных байтов в выходном буфере.
- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13152) — Получить фрагмент выходных данных.
- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13139) — Вернуть 1, если указанное число байтов помещается в UsefulOutBuf.
- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L4486)
- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L4491)
- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L4496)
- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3947)
- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L4913)
- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L5986)
- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L3560)
- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6066)
- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L3520)
- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L3531)
- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6071)
- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6076)
- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4174)
- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4179)
- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4288)
- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4184)
- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L3565)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
