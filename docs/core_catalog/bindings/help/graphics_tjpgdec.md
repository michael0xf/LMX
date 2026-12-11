# graphics:tjpgdec — method reference

Pinned source version: `R0.03 + official patch1 (2023-05-17; build view)`. License: ChaN permissive notice.

<a id="example"></a>
## LMX example · `jd_prepare`

The source contains 16 zero bytes. Supply a fresh decoder, a 4096-byte workspace and a `readBytes` callback returning 0 at end of input.

```lm2
ReadJpegHeader:
    @image\tjpgdec\JDEC: decoder
    image\tjpgdec\jd_prepare_infunc_callback: readBytes
    @: pool
    @: source
    return: image\tjpgdec\JRESULT
    run:
        size_t: capacity 4096
        return: image\tjpgdec\jd_prepare(decoder readBytes pool capacity source)
```

The stream ends before a JPEG start marker is found. Code `JDR_INP` (2) prevents further decoding.

[`jd_prepare`](#method-capi_2d369764c2d816c7)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jd` | `@JDEC` | Initialized decompression object |
| `outfunc` | `jd_decomp_outfunc_callback` | RGB output function |
| `scale` | `uint8_t` | Output de-scaling factor (0 to 3) |

**LMX result type:** `JRESULT`.

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Native result:** `JRESULT`.

**Call shape [`jd_decomp`](../image.lm2#L83265):**

```lm2
image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
```

**C implementation:** [tjpgd.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1118)

Source: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) · [tjpgd.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1119) · [tjpgd.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1120) · [tjpgd.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

TJpgDec API functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jd` | `@JDEC` | Blank decompressor object |
| `infunc` | `jd_prepare_infunc_callback` | JPEG strem input function |
| `pool` | `@` | Working buffer for the decompression session |
| `sz_pool` | `size_t` | Size of working buffer |
| `dev` | `@` | I/O device identifier for the session |

**LMX result type:** `JRESULT`.

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

**Native result:** `JRESULT`.

**Call shape [`jd_prepare`](../image.lm2#L83284):**

```lm2
image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
```

**C implementation:** [tjpgd.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-962)

Source: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94) · [tjpgd.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L967) · [tjpgd.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L964) · [tjpgd.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L963) · [tjpgd.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L965) · [tjpgd.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)
