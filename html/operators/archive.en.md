# Archives and compression

Archives and compression — the heatshrink, LZ4, LZMA SDK, microtar, miniz, MiniZip, xxHash, zip, zlib and Zstandard libraries.

[All operator groups](../operators.en.md)

Group: `archive`.

An archive stores named entries; a compression codec transforms a sequence of bytes. Select an archive entry to access a contained file, or choose a codec and a suitable output buffer for a standalone block. Dictionaries and checksums complement these operations.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Archive entries and files](archive--archives.en.md) | 267 |
| [Decompression](archive--decompression.en.md) | 139 |
| [Compression](archive--compression.en.md) | 165 |
| [Dictionaries and stream options](archive--dictionaries.en.md) | 116 |
| [Checksums](archive--checksums.en.md) | 54 |
| [Buffers and support operations](archive--support.en.md) | 223 |

## Example: sizing a buffer before compression

For a ten-byte input block, `LZ4_compressBound` returns `26`, a sufficient capacity for the compressed block. Compression itself reports the actual number of bytes written.

```lmx
CompressionCapacity:
    int: inputSize 10
    return: int
    run:
        return: C99Direct_capi_0ee85d15bc2c0093\invoke(inputSize := inputSize)
```

Calling `CompressionCapacity\run(inputSize := 257)` returns `274`. Both cases are included in the [LMX example and tests](../../docs/core_catalog/bindings/systems_lz4.help.lmx); see [compression operations](archive--compression.en.md) for the available methods.

[All operator groups](../operators.en.md)
