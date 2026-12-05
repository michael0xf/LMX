# Архивы и сжатие

Архивы и сжатие — библиотеки heatshrink, LZ4, LZMA SDK, microtar, miniz, MiniZip, xxHash, zip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md)

Группа: `archive`.

Архив хранит именованные записи, а кодек сжатия преобразует последовательность байтов. Для файла в архиве выбирают запись; для отдельного блока — кодер и подходящий выходной буфер. Словари и контрольные суммы дополняют эти операции.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Архивные записи и файлы](archive--archives.ru.md) | 267 |
| [Распаковка](archive--decompression.ru.md) | 139 |
| [Сжатие](archive--compression.ru.md) | 165 |
| [Словари и параметры потока](archive--dictionaries.ru.md) | 116 |
| [Контрольные суммы](archive--checksums.ru.md) | 54 |
| [Буферы и служебные операции](archive--support.ru.md) | 223 |

## Пример: размер буфера перед сжатием

Для исходного блока из десяти байтов `LZ4_compressBound` возвращает `26`: такой ёмкости достаточно для сжатого блока. Фактическое число записанных байтов получают после сжатия.

```lmx
CompressionCapacity:
    int: inputSize 10
    return: int
    run:
        return: C99Direct_capi_0ee85d15bc2c0093\invoke(inputSize := inputSize)
```

Вызов `CompressionCapacity\run(inputSize := 257)` возвращает `274`. Оба случая приведены в [LMX-примере и проверках](../../docs/core_catalog/bindings/systems_lz4.help.lmx); [операции сжатия](archive--compression.ru.md) описаны отдельно.

[Все группы операторов](../operators.ru.md)
