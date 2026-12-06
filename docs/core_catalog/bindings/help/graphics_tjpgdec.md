# graphics:tjpgdec — method reference

Pinned source version: `R0.03 + official patch1 (2023-05-17; build view)`. License: ChaN permissive notice.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `jd` | `JDEC *` | Parameter of the source C declaration. |
| `outfunc` | `int ( * ) ( JDEC * , void * , JRECT * )` | Parameter of the source C declaration. |
| `scale` | `uint8_t` | Parameter of the source C declaration. |

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Native result:** `JRESULT`.

**Call shape:**

```lm2
image\tjpgdec\jd_decomp(jd := input_jd; outfunc := input_outfunc; scale := input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `jd` | `JDEC *` | Parameter of the source C declaration. |
| `infunc` | `size_t ( * ) ( JDEC * , uint8_t * , size_t )` | Parameter of the source C declaration. |
| `pool` | `void *` | Parameter of the source C declaration. |
| `sz_pool` | `size_t` | Parameter of the source C declaration. |
| `dev` | `void *` | Parameter of the source C declaration. |

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

TJpgDec API functions

**Native result:** `JRESULT`.

**Call shape:**

```lm2
image\tjpgdec\jd_prepare(jd := input_jd; infunc := input_infunc; pool := input_pool; sz_pool := input_sz_pool; dev := input_dev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94)
