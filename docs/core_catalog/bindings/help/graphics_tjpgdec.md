# graphics:tjpgdec — method reference

Pinned source version: `R0.03 + official patch1 (2023-05-17; build view)`. License: ChaN permissive notice.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tjpgd.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1118)

Source: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) · [tjpgd.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1119) · [tjpgd.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1120) · [tjpgd.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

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

TJpgDec API functions

**Native result:** `JRESULT`.

**Call shape [`jd_prepare`](../image.lm2#L83284):**

```lm2
image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tjpgd.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-962)

Source: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94) · [tjpgd.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L967) · [tjpgd.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L964) · [tjpgd.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L963) · [tjpgd.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L965) · [tjpgd.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)
