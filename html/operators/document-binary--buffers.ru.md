# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | Чтение и запись MessagePack, теги и деревья. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |

<a id="purpose-buffers"></a>
## Байтовые буферы

Буфер описывается адресом и длиной; срез меняет доступный диапазон. Операции UsefulBuf копируют и сравнивают байты, а функции загрузки и сохранения чисел учитывают порядок байтов формата.

### Диапазоны, срезы и копирование

- `document\binary\UsefulBufC_Unconst`
- `document\binary\UsefulBufUtil_CopyDoubleToUint64` — Скопировать представление `double` в `uint64_t`.
- `document\binary\UsefulBufUtil_CopyFloatToUint32` — Скопировать представление `float` в `uint32_t`.
- `document\binary\UsefulBufUtil_CopyUint32ToFloat` — Скопировать представление `uint32_t` в `float`.
- `document\binary\UsefulBufUtil_CopyUint64ToDouble` — Скопировать представление `uint64_t` в `double`.
- `document\binary\UsefulBuf_Compare` — Сравнить два `UsefulBufC`.
- `document\binary\UsefulBuf_Const` — Преобразовать изменяемый `UsefulBuf` в неизменяемый `UsefulBufC`.
- `document\binary\UsefulBuf_Copy` — Скопировать один `UsefulBuf` в другой.
- `document\binary\UsefulBuf_CopyOffset` — Скопировать один `UsefulBuf` в другой с заданным смещением.
- `document\binary\UsefulBuf_CopyPtr` — Скопировать данные по указателю в `UsefulBuf`.
- `document\binary\UsefulBuf_FindBytes` — Найти один `UsefulBufC` внутри другого.
- `document\binary\UsefulBuf_FromSZ` — Преобразовать строку с завершающим нулём в `UsefulBufC`.
- `document\binary\UsefulBuf_Head` — Получить укороченный UsefulBufC.
- `document\binary\UsefulBuf_OffsetToPointer` — Преобразовать смещение в указатель с проверкой границ.
- `document\binary\UsefulBuf_PointerToOffset` — Преобразовать указатель в смещение с проверкой границ.
- `document\binary\UsefulBuf_Set` — Заполнить все байты UsefulBuf заданным значением, например нулём.
- `document\binary\UsefulBuf_Tail` — Получить байты с конца UsefulBufC.
- `document\binary\UsefulBuf_Unconst` — Преобразовать неизменяемый `UsefulBufC` в изменяемый `UsefulBuf`.
- `document\binary\UsefulOutBuf_CopyOut` — Скопировать заполненную часть данных в заданный буфер.

### Память и вспомогательные буферы

- `document\binary\UsefulInputBuf_BytesAvailable` — Проверить наличие непрочитанных байтов.
- `document\binary\UsefulInputBuf_BytesUnconsumed` — Получить число непрочитанных байтов от курсора до конца буфера.
- `document\binary\UsefulInputBuf_Init` — Инициализировать структуру UsefulInputBuf перед использованием.
- `document\binary\UsefulInputBuf_OffsetToPointer` — Преобразовать смещение в указатель с проверкой границ.
- `document\binary\UsefulInputBuf_PointerToOffset` — Преобразовать указатель в смещение с проверкой границ.
- `document\binary\UsefulInputBuf_Seek` — Задать текущую позицию во входном буфере.
- `document\binary\UsefulInputBuf_SetBufferLength` — Изменить длину входного буфера.
- `document\binary\UsefulInputBuf_Tell` — Получить текущую позицию во входном буфере.
- `document\binary\UsefulOutBuf_Init` — Инициализировать запись и задать выходной буфер.
- `document\binary\UsefulOutBuf_OutUBuf` — Получить записанные данные из UsefulOutBuf.
- `document\binary\UsefulOutBuf_Reset` — Сбросить UsefulOutBuf для повторного использования.
- `document\binary\UsefulOutBuf_RetrieveOutputStorage` — Получить буфер, переданный в UsefulOutBuf_Init().
- `document\binary\UsefulOutBuf_RoomLeft` — Получить число неиспользованных байтов в выходном буфере.
- `document\binary\UsefulOutBuf_SubString` — Получить фрагмент выходных данных.
- `document\binary\UsefulOutBuf_WillItFit` — Вернуть 1, если указанное число байтов помещается в UsefulOutBuf.
- `document\binary\mpack_memcmp`
- `document\binary\mpack_memcpy`
- `document\binary\mpack_memmove`
- `document\binary\mpack_memset`
- `document\binary\mpack_realloc`
- `document\binary\mpack_strlen`
- `document\binary\mpack_track_bytes`
- `document\binary\mpack_track_check_empty`
- `document\binary\mpack_track_destroy`
- `document\binary\mpack_track_element`
- `document\binary\mpack_track_grow`
- `document\binary\mpack_track_init`
- `document\binary\mpack_track_pop`
- `document\binary\mpack_track_pop_builder`
- `document\binary\mpack_track_push`
- `document\binary\mpack_track_push_builder`
- `document\binary\mpack_track_str_bytes_all`

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
