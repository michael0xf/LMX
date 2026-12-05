# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |

<a id="purpose-buffers"></a>
## Байтовые буферы

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L465)
- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L466) — Скопировать представление `double` в `uint64_t`.
- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L467) — Скопировать представление `float` в `uint32_t`.
- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L468) — Скопировать представление `uint32_t` в `float`.
- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L469) — Скопировать представление `uint64_t` в `double`.
- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L470) — Сравнить два `UsefulBufC`.
- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L471) — Преобразовать изменяемый `UsefulBuf` в неизменяемый `UsefulBufC`.
- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L472) — Скопировать один `UsefulBuf` в другой.
- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L473) — Скопировать один `UsefulBuf` в другой с заданным смещением.
- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L474) — Скопировать данные по указателю в `UsefulBuf`.
- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L478) — Найти один `UsefulBufC` внутри другого.
- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L479) — Преобразовать строку с завершающим нулём в `UsefulBufC`.
- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L480) — Получить укороченный UsefulBufC.
- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L489) — Преобразовать смещение в указатель с проверкой границ.
- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L490) — Преобразовать указатель в смещение с проверкой границ.
- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L491) — Заполнить все байты UsefulBuf заданным значением, например нулём.
- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L492) — Получить байты с конца UsefulBufC.
- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L493) — Преобразовать неизменяемый `UsefulBufC` в изменяемый `UsefulBuf`.
- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L494) — Проверить наличие непрочитанных байтов.
- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L495) — Получить число непрочитанных байтов от курсора до конца буфера.
- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L506) — Инициализировать структуру UsefulInputBuf перед использованием.
- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L507) — Преобразовать смещение в указатель с проверкой границ.
- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L508) — Преобразовать указатель в смещение с проверкой границ.
- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L510) — Задать текущую позицию во входном буфере.
- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L511) — Изменить длину входного буфера.
- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L512) — Получить текущую позицию во входном буфере.
- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L524) — Скопировать заполненную часть данных в заданный буфер.
- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L528) — Инициализировать запись и задать выходной буфер.
- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L540) — Получить записанные данные из UsefulOutBuf.
- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L541) — Сбросить UsefulOutBuf для повторного использования.
- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L542) — Получить буфер, переданный в UsefulOutBuf_Init().
- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L543) — Получить число неиспользованных байтов в выходном буфере.
- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L544) — Получить фрагмент выходных данных.
- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L545) — Вернуть 1, если указанное число байтов помещается в UsefulOutBuf.
- [`document\binary\mpack_memcmp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L221)
- [`document\binary\mpack_memcpy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L222)
- [`document\binary\mpack_memmove`](../../docs/core_catalog/catalog/archives_mpack.lmx#L223)
- [`document\binary\mpack_memset`](../../docs/core_catalog/catalog/archives_mpack.lmx#L224)
- [`document\binary\mpack_realloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L351)
- [`document\binary\mpack_strlen`](../../docs/core_catalog/catalog/archives_mpack.lmx#L371)
- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L415)
- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/catalog/archives_mpack.lmx#L416)
- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L417)
- [`document\binary\mpack_track_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L418)
- [`document\binary\mpack_track_grow`](../../docs/core_catalog/catalog/archives_mpack.lmx#L419)
- [`document\binary\mpack_track_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L420)
- [`document\binary\mpack_track_pop`](../../docs/core_catalog/catalog/archives_mpack.lmx#L422)
- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L423)
- [`document\binary\mpack_track_push`](../../docs/core_catalog/catalog/archives_mpack.lmx#L424)
- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L425)
- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/catalog/archives_mpack.lmx#L426)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
