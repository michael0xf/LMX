# science_extra:erfa — method reference

Pinned source version: `2.0.1`. License: BSD-3-Clause (ERFA/SOFA-derived notice retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_bde448c0023b3706"></a>
## `eraA2af`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `angle` | `double` | [in] angle in radians |
| `sign` | `@char` | [out] '+' or '-' |
| `idmsf` | `int_array_4_parameter` | [out] degrees, arcminutes, arcseconds, fraction |

```c
void eraA2af ( int ndp , double angle , char * sign , int idmsf [ 4 ] )
```

VectorMatrix/AngleOps

**Native result:** `void`.

**Call shape [`eraA2af`](../astro.lm2#L3657):**

```lm2
astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [a2af.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-4)

Source: [erfa.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L442) · [erfa.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443) · [a2af.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2af.c#L14) · [a2af.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2af.c#L18) · [a2af.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2af.c#L13) · [a2af.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2af.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3ea308b92df3baa5"></a>
## `eraA2tf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `angle` | `double` | [in] angle in radians |
| `sign` | `@char` | [out] '+' or '-' |
| `ihmsf` | `int_array_4_parameter` | [out] hours, minutes, seconds, fraction |

```c
void eraA2tf ( int ndp , double angle , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Call shape [`eraA2tf`](../astro.lm2#L3671):**

```lm2
astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [a2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-4)

Source: [erfa.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444) · [a2tf.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2tf.c#L14) · [a2tf.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2tf.c#L18) · [a2tf.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2tf.c#L13) · [a2tf.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2tf.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff365e3a0423b5da"></a>
## `eraAb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pnat` | `double_array_3_parameter` | [in] natural direction to the source (unit vector) |
| `v` | `double_array_3_parameter` | [in] observer barycentric velocity in units of c |
| `s` | `double` | [in] distance between the Sun and the observer (au) |
| `bm1` | `double` | [in] sqrt(1-\|v\|^2): reciprocal of Lorenz factor |
| `ppr` | `double_array_3_parameter` | [out] proper direction to source (unit vector) |

```c
void eraAb ( double pnat [ 3 ] , double v [ 3 ] , double s , double bm1 , double ppr [ 3 ] )
```

Astronomy/Astrometry

**Native result:** `void`.

**Call shape [`eraAb`](../astro.lm2#L1023):**

```lm2
astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ab.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-4)

Source: [erfa.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L60) · [erfa.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61) · [ab.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ab.c#L18) · [ab.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ab.c#L15) · [ab.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ab.c#L21) · [ab.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ab.c#L17) · [ab.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ab.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f1f961242d064650"></a>
## `eraAe2hd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `az` | `double` | [in] azimuth (radians) |
| `el` | `double` | [in] altitude (informally, elevation) (radians) |
| `phi` | `double` | [in] site latitude (radians) |
| `ha` | `@double` | [out] hour angle (local) (radians) |
| `dec` | `@double` | [out] declination (radians) |

```c
void eraAe2hd ( double az , double el , double phi , double * ha , double * dec )
```

Astronomy/HorizonEquatorial

**Native result:** `void`.

**Call shape [`eraAe2hd`](../astro.lm2#L2793):**

```lm2
astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ae2hd.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-3)

Source: [erfa.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L423) · [erfa.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424) · [ae2hd.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ae2hd.c#L14) · [ae2hd.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ae2hd.c#L20) · [ae2hd.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ae2hd.c#L15) · [ae2hd.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ae2hd.c#L19) · [ae2hd.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ae2hd.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4129ce2fef72493d"></a>
## `eraAf2a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `char` | [in] sign: '-' = negative, otherwise positive |
| `ideg` | `int` | [in] degrees |
| `iamin` | `int` | [in] arcminutes |
| `asec` | `double` | [in] arcseconds |
| `rad` | `@double` | [out] angle in radians |

**LMX result type:** `int`.

```c
int eraAf2a ( char s , int ideg , int iamin , double asec , double * rad )
```

**Native result:** `int`.

**Call shape [`eraAf2a`](../astro.lm2#L589):**

```lm2
astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [af2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-5)

Source: [erfa.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445) · [af2a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L17) · [af2a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L16) · [af2a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L15) · [af2a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L20) · [af2a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d75e5c4f7bf302fb"></a>
## `eraAnp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] angle (radians) |

**LMX result type:** `double`.

```c
double eraAnp ( double a )
```

**Native result:** `double`.

**LMX example:**

```lm2
astro\erfa\eraAnp(-0.1)
```

Source-grounded example from the component help. Expected result: 6.183185307179587. Execution: NOT_RUN.

**Call shape [`eraAnp`](../astro.lm2#L12):**

```lm2
astro\erfa\eraAnp(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anp.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=en#line-4)

Source: [erfa.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446) · [anp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/anp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f8c98d4361137977"></a>
## `eraAnpm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] angle (radians) |

**LMX result type:** `double`.

```c
double eraAnpm ( double a )
```

**Native result:** `double`.

**Call shape [`eraAnpm`](../astro.lm2#L17):**

```lm2
astro\erfa\eraAnpm(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [anpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=en#line-4)

Source: [erfa.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447) · [anpm.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/anpm.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9641288de014e81e"></a>
## `eraApcg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `double_array_2_by_3_parameter` | [in] Earth barycentric pos/vel (au, au/day) |
| `ehp` | `double_array_3_parameter` | [in] Earth heliocentric position (au) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcg ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcg`](../astro.lm2#L1410):**

```lm2
astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apcg.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-3)

Source: [erfa.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63) · [apcg.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L26) · [apcg.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L20) · [apcg.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L21) · [apcg.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L22) · [apcg.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c18a7e65781cbb04"></a>
## `eraApcg13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcg13 ( double date1 , double date2 , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcg13`](../astro.lm2#L3429):**

```lm2
astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apcg13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-3)

Source: [erfa.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66) · [apcg13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg13.c#L23) · [apcg13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg13.c#L19) · [apcg13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg13.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b1ce12b61a28f528"></a>
## `eraApci`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `double_array_2_by_3_parameter` | [in] Earth barycentric position/velocity (au, au/day) |
| `ehp` | `double_array_3_parameter` | [in] Earth heliocentric position (au) |
| `x` | `double` | [in] CIP X,Y (components of unit vector) (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] CIP X,Y (components of unit vector) (argument 2 of the source group `x, y`). |
| `s` | `double` | [in] the CIO locator s (radians) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApci ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApci`](../astro.lm2#L1393):**

```lm2
astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apci.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-3)

Source: [erfa.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67) · [apci.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L30) · [apci.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L22) · [apci.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L23) · [apci.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L24) · [apci.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L25) · [apci.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L27) · [apci.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L26)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f752eef5efb3ff57"></a>
## `eraApci13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |
| `eo` | `@double` | [out] equation of the origins (ERA-GST, radians) |

```c
void eraApci13 ( double date1 , double date2 , eraASTROM * astrom , double * eo )
```

**Native result:** `void`.

**Call shape [`eraApci13`](../astro.lm2#L3477):**

```lm2
astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-3)

Source: [erfa.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71) · [apci13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci13.c#L24) · [apci13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci13.c#L20) · [apci13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci13.c#L21) · [apci13.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci13.c#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2cabe8723cb5562f"></a>
## `eraApco`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `double_array_2_by_3_parameter` | [in] Earth barycentric PV (au, au/day, Note 2) |
| `ehp` | `double_array_3_parameter` | [in] Earth heliocentric P (au, Note 2) |
| `x` | `double` | [in] CIP X,Y (components of unit vector) (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] CIP X,Y (components of unit vector) (argument 2 of the source group `x, y`). |
| `s` | `double` | [in] the CIO locator s (radians) |
| `theta` | `double` | [in] Earth rotation angle (radians) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 3) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 3) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic, Note 3) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 4) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 4) (argument 2 of the source group `xp, yp`). |
| `sp` | `double` | [in] the TIO locator s' (radians, Note 4) |
| `refa` | `double` | [in] refraction constant A (radians, Note 5) |
| `refb` | `double` | [in] refraction constant B (radians, Note 5) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApco ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , double theta , double elong , double phi , double hm , double xp , double yp , double sp , double refa , double refb , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApco`](../astro.lm2#L1370):**

```lm2
astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-4)

Source: [erfa.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73) · [apco.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L39) · [apco.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L23) · [apco.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L24) · [apco.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L25) · [apco.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L26) · [apco.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L30) · [apco.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L32) · [apco.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L31) · [apco.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L35) · [apco.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L36) · [apco.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L28) · [apco.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L34) · [apco.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L29) · [apco.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L27) · [apco.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6392f7b04d673f98"></a>
## `eraApco13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds, Note 3) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 4) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 4) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic, Notes 4,6) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 6) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 7) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |
| `eo` | `@double` | [out] equation of the origins (ERA-GST, radians) |

**LMX result type:** `int`.

```c
int eraApco13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom , double * eo )
```

**Native result:** `int`.

**Call shape [`eraApco13`](../astro.lm2#L2130):**

```lm2
astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-4)

Source: [erfa.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80) · [apco13.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L37) · [apco13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L26) · [apco13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L27) · [apco13.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L54) · [apco13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L29) · [apco13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L28) · [apco13.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L31) · [apco13.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L33) · [apco13.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L32) · [apco13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L24) · [apco13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L25) · [apco13.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L34) · [apco13.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_11f913ec19c559ef"></a>
## `eraApcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `pv` | `double_array_2_by_3_parameter` | [in] observer's geocentric pos/vel (m, m/s) |
| `ebpv` | `double_array_2_by_3_parameter` | [in] Earth barycentric PV (au, au/day) |
| `ehp` | `double_array_3_parameter` | [in] Earth heliocentric P (au) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcs ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcs`](../astro.lm2#L1298):**

```lm2
astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apcs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-4)

Source: [erfa.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84) · [apcs.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L29) · [apcs.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L22) · [apcs.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L23) · [apcs.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L25) · [apcs.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L26) · [apcs.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b997d9b7d2b39929"></a>
## `eraApcs13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `pv` | `double_array_2_by_3_parameter` | [in] observer's geocentric pos/vel |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcs13 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcs13`](../astro.lm2#L1425):**

```lm2
astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apcs13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-3)

Source: [erfa.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87) · [apcs13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs13.c#L24) · [apcs13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs13.c#L19) · [apcs13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs13.c#L20) · [apcs13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs13.c#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b994973c0d659b75"></a>
## `eraAper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] Earth rotation angle (radians, Note 2) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |

```c
void eraAper ( double theta , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraAper`](../astro.lm2#L3589):**

```lm2
astro\erfa\eraAper(input_theta input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [aper.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-3)

Source: [erfa.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89) · [aper.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper.c#L14) · [aper.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_da0fc0d436c2e8a7"></a>
## `eraAper13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ut11` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |

```c
void eraAper13 ( double ut11 , double ut12 , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraAper13`](../astro.lm2#L3441):**

```lm2
astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [aper13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-3)

Source: [erfa.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90) · [aper13.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper13.c#L15) · [aper13.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper13.c#L13) · [aper13.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper13.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1b652591afe78167"></a>
## `eraApio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sp` | `double` | [in] the TIO locator s' (radians, Note 1) |
| `theta` | `double` | [in] Earth rotation angle (radians) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 2) |
| `phi` | `double` | [in] geodetic latitude (radians, Note 2) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic Note 2) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 3) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 3) (argument 2 of the source group `xp, yp`). |
| `refa` | `double` | [in] refraction constant A (radians, Note 4) |
| `refb` | `double` | [in] refraction constant B (radians, Note 4) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApio ( double sp , double theta , double elong , double phi , double hm , double xp , double yp , double refa , double refb , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApio`](../astro.lm2#L2247):**

```lm2
astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apio.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-4)

Source: [erfa.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91) · [apio.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L29) · [apio.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L21) · [apio.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L23) · [apio.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L22) · [apio.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L25) · [apio.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L26) · [apio.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L19) · [apio.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L20) · [apio.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7d16dc7a278e65c0"></a>
## `eraApio13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 3) |
| `phi` | `double` | [in] geodetic latitude (radians, Note 3) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic Notes 4,6) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 6) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 7) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

**LMX result type:** `int`.

```c
int eraApio13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom )
```

**Native result:** `int`.

**Call shape [`eraApio13`](../astro.lm2#L2220):**

```lm2
astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-4)

Source: [erfa.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95) · [apio13.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L32) · [apio13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L21) · [apio13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L22) · [apio13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L24) · [apio13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L23) · [apio13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L26) · [apio13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L28) · [apio13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L27) · [apio13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L19) · [apio13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L20) · [apio13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L29) · [apio13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L25)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_35e679a3d0933544"></a>
## `eraAtcc13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS right ascension at J2000.0 (radians, Note 1) |
| `dc` | `double` | [in] ICRS declination at J2000.0 (radians, Note 1) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 2) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ra` | `@double` | [out] ICRS astrometric RA (radians) |
| `da` | `@double` | [out] ICRS astrometric Dec (radians) |

```c
void eraAtcc13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ra , double * da )
```

**Native result:** `void`.

**Call shape [`eraAtcc13`](../astro.lm2#L2303):**

```lm2
astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atcc13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-3)

Source: [erfa.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99) · [atcc13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L26) · [atcc13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L22) · [atcc13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L23) · [atcc13.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L17) · [atcc13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L19) · [atcc13.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L18) · [atcc13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L20) · [atcc13.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L16) · [atcc13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5f36dfcc0cef4539"></a>
## `eraAtccq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS RA at J2000.0 (radians) |
| `dc` | `double` | [in] ICRS Dec at J2000.0 (radians) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 3) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `ra` | `@double` | [out] ICRS astrometric RA (radians) |
| `da` | `@double` | [out] ICRS astrometric Dec (radians) |

```c
void eraAtccq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ra , double * da )
```

**Native result:** `void`.

**Call shape [`eraAtccq`](../astro.lm2#L2487):**

```lm2
astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atccq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-3)

Source: [erfa.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103) · [atccq.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L29) · [atccq.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L48) · [atccq.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L24) · [atccq.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L26) · [atccq.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L25) · [atccq.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L27) · [atccq.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9b9506036c1f2dc4"></a>
## `eraAtci13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS right ascension at J2000.0 (radians, Note 1) |
| `dc` | `double` | [in] ICRS declination at J2000.0 (radians, Note 1) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 2) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ri` | `@double` | [out] CIRS geocentric RA (radians) |
| `di` | `@double` | [out] CIRS geocentric Dec (radians) |
| `eo` | `@double` | [out] equation of the origins (ERA-GST, radians, Note 5) |

```c
void eraAtci13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ri , double * di , double * eo )
```

**Native result:** `void`.

**Call shape [`eraAtci13`](../astro.lm2#L2276):**

```lm2
astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-3)

Source: [erfa.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106) · [atci13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L21) · [atci13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L22) · [atci13.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L16) · [atci13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L25) · [atci13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L26) · [atci13.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L18) · [atci13.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L17) · [atci13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L19) · [atci13.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L15) · [atci13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6de117ee0c709430"></a>
## `eraAtciq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS RA at J2000.0 (radians, Note 1) |
| `dc` | `double` | [in] ICRS Dec at J2000.0 (radians, Note 1) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 2) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `ri` | `@double` | [out] CIRS RA (radians) |
| `di` | `@double` | [out] CIRS Dec (radians) |

```c
void eraAtciq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Call shape [`eraAtciq`](../astro.lm2#L2511):**

```lm2
astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atciq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-3)

Source: [erfa.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110) · [atciq.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L28) · [atciq.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L23) · [atciq.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L47) · [atciq.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L25) · [atciq.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L24) · [atciq.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L26) · [atciq.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L27)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e79a904e5f5a16e2"></a>
## `eraAtciqn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS RA at J2000.0 (radians) |
| `dc` | `double` | [in] ICRS Dec at J2000.0 (radians) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 3) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `n` | `int` | [in] number of bodies |
| `b` | `eraLDBODY_array` | [in] data for each of the n bodies: |
| `ri` | `@double` | [out] CIRS RA (radians) |
| `di` | `@double` | [out] CIRS Dec (radians) |

```c
void eraAtciqn ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * ri , double * di )
```

**Native result:** `void`.

**Call shape [`eraAtciqn`](../astro.lm2#L2462):**

```lm2
astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atciqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-3)

Source: [erfa.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113) · [atciqn.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L32) · [atciqn.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L50) · [atciqn.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L27) · [atciqn.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L56) · [atciqn.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L49) · [atciqn.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L29) · [atciqn.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L28) · [atciqn.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L30) · [atciqn.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e2f7313009c21a01"></a>
## `eraAtciqz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS astrometric RA (radians) |
| `dc` | `double` | [in] ICRS astrometric Dec (radians) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `ri` | `@double` | [out] CIRS RA (radians) |
| `di` | `@double` | [out] CIRS Dec (radians) |

```c
void eraAtciqz ( double rc , double dc , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Call shape [`eraAtciqz`](../astro.lm2#L3494):**

```lm2
astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atciqz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-3)

Source: [erfa.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116) · [atciqz.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqz.c#L24) · [atciqz.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqz.c#L23) · [atciqz.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqz.c#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff2ea1a979a80e1f"></a>
## `eraAtco13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS RA at J2000.0 (radians, Note 1) |
| `dc` | `double` | [in] ICRS Dec at J2000.0 (radians, Note 1) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 2) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds, Note 5) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 6) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 6) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic, Notes 6,8) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 8) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 9) |
| `aob` | `@double` | [out] observed azimuth (radians: N=0,E=90) |
| `zob` | `@double` | [out] observed zenith distance (radians) |
| `hob` | `@double` | [out] observed hour angle (radians) |
| `dob` | `@double` | [out] observed declination (radians) |
| `rob` | `@double` | [out] observed right ascension (CIO-based, radians) |
| `eo` | `@double` | [out] equation of the origins (ERA-GST, radians) |

**LMX result type:** `int`.

```c
int eraAtco13 ( double rc , double dc , double pr , double pd , double px , double rv , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob , double * eo )
```

**Native result:** `int`.

**Call shape [`eraAtco13`](../astro.lm2#L2186):**

```lm2
astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-4)

Source: [erfa.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118) · [atco13.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L41) · [atciq.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L23) · [atco13.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L174) · [atco13.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L44) · [atco13.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L30) · [atco13.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L31) · [atco13.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L46) · [atco13.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L33) · [atco13.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L43) · [atco13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L25) · [atco13.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L32) · [atco13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L35) · [atco13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L24) · [atco13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L26) · [atco13.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L37) · [atco13.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L45) · [atco13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L27) · [atco13.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L36) · [atco13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L28) · [atco13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L29) · [atco13.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L38) · [atco13.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L34) · [atco13.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3697f0fcb511338c"></a>
## `eraAtic13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ri` | `double` | [in] CIRS geocentric RA (radians) |
| `di` | `double` | [in] CIRS geocentric Dec (radians) |
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc` | `@double` | [out] ICRS astrometric RA (radians) |
| `dc` | `@double` | [out] ICRS astrometric Dec (radians) |
| `eo` | `@double` | [out] equation of the origins (ERA-GST, radians, Note 4) |

```c
void eraAtic13 ( double ri , double di , double date1 , double date2 , double * rc , double * dc , double * eo )
```

**Native result:** `void`.

**Call shape [`eraAtic13`](../astro.lm2#L2724):**

```lm2
astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atic13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-3)

Source: [erfa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125) · [atic13.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L14) · [atic13.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L15) · [atic13.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L18) · [atic13.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L13) · [atic13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7e1fa7c37acdbbbe"></a>
## `eraAticq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ri` | `double` | [in] CIRS RA (radians) |
| `di` | `double` | [in] CIRS Dec (radians) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `rc` | `@double` | [out] ICRS astrometric RA (radians) |
| `dc` | `@double` | [out] ICRS astrometric Dec (radians) |

```c
void eraAticq ( double ri , double di , eraASTROM * astrom , double * rc , double * dc )
```

**Native result:** `void`.

**Call shape [`eraAticq`](../astro.lm2#L3510):**

```lm2
astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [aticq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-3)

Source: [erfa.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128) · [aticq.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticq.c#L21) · [aticq.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticq.c#L40) · [aticq.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticq.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_677019739754799e"></a>
## `eraAticqn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ri` | `double` | [in] CIRS RA (radians) |
| `di` | `double` | [in] CIRS Dec (radians) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `n` | `int` | [in] number of bodies |
| `b` | `eraLDBODY_array` | [in] data for each of the n bodies: |
| `rc` | `@double` | [out] ICRS astrometric RA (radians) |
| `dc` | `@double` | [out] ICRS astrometric Dec (radians) |

```c
void eraAticqn ( double ri , double di , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * rc , double * dc )
```

**Native result:** `void`.

**Call shape [`eraAticqn`](../astro.lm2#L3462):**

```lm2
astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [aticqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-3)

Source: [erfa.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130) · [aticqn.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L25) · [aticqn.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L43) · [aticqn.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L49) · [aticqn.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L24) · [aticqn.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eca2081316433be3"></a>
## `eraAtio13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ri` | `double` | [in] CIRS right ascension (CIO-based, radians) |
| `di` | `double` | [in] CIRS declination (radians) |
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds, Note 3) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 4) |
| `phi` | `double` | [in] geodetic latitude (radians, Note 4) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic Notes 4,6) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 5) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 6) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 7) |
| `aob` | `@double` | [out] observed azimuth (radians: N=0,E=90) |
| `zob` | `@double` | [out] observed zenith distance (radians) |
| `hob` | `@double` | [out] observed hour angle (radians) |
| `dob` | `@double` | [out] observed declination (radians) |
| `rob` | `@double` | [out] observed right ascension (CIO-based, radians) |

**LMX result type:** `int`.

```c
int eraAtio13 ( double ri , double di , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Native result:** `int`.

**Call shape [`eraAtio13`](../astro.lm2#L2094):**

```lm2
astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-4)

Source: [erfa.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132) · [atio13.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L34) · [atio13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L20) · [atio13.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L37) · [atio13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L23) · [atio13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L24) · [atio13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L26) · [atio13.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L36) · [atio13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L25) · [atio13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L28) · [atio13.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L30) · [atio13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L19) · [atio13.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L38) · [atio13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L29) · [atio13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L21) · [atio13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L22) · [atio13.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L31) · [atio13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L27) · [atio13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c3f2da91d5d49571"></a>
## `eraAtioq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ri` | `double` | [in] CIRS right ascension |
| `di` | `double` | [in] CIRS declination |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `aob` | `@double` | [out] observed azimuth (radians: N=0,E=90) |
| `zob` | `@double` | [out] observed zenith distance (radians) |
| `hob` | `@double` | [out] observed hour angle (radians) |
| `dob` | `@double` | [out] observed declination (radians) |
| `rob` | `@double` | [out] observed right ascension (CIO-based, radians) |

```c
void eraAtioq ( double ri , double di , eraASTROM * astrom , double * aob , double * zob , double * hob , double * dob , double * rob )
```

**Native result:** `void`.

**Call shape [`eraAtioq`](../astro.lm2#L3533):**

```lm2
astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atioq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-3)

Source: [erfa.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138) · [atioq.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L40) · [atioq.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L21) · [atioq.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L20) · [atioq.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L43) · [atioq.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L42) · [atioq.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L19) · [atioq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L44) · [atioq.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38f8cab91a6cb835"></a>
## `eraAtoc13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const_char_ptr` | [in] type of coordinates - "R", "H" or "A" |
| `ob1` | `double` | [in] observed Az, HA or RA (radians; Az is N=0,E=90) |
| `ob2` | `double` | [in] observed ZD or Dec (radians) |
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds, Note 5) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 6) |
| `phi` | `double` | [in] geodetic latitude (radians, Note 6) |
| `hm` | `double` | [in] height above ellipsoid (m, geodetic Notes 6,8) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 8) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 9) |
| `rc` | `@double` | [out] ICRS astrometric RA (radians) |
| `dc` | `@double` | [out] ICRS astrometric Dec (radians) |

**LMX result type:** `int`.

```c
int eraAtoc13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * rc , double * dc )
```

**Native result:** `int`.

**Call shape [`eraAtoc13`](../astro.lm2#L665):**

```lm2
astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atoc13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-4)

Source: [erfa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141) · [atoc13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L35) · [atoc13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L24) · [atoc13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L25) · [atoc13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L27) · [atoc13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L20) · [atoc13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L21) · [atoc13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L26) · [atoc13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L29) · [atoc13.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L31) · [atoc13.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L30) · [atoc13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L19) · [atoc13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L22) · [atoc13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L23) · [atoc13.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L32) · [atoc13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4bc39aa12870d107"></a>
## `eraAtoi13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const_char_ptr` | [in] type of coordinates - "R", "H" or "A" |
| `ob1` | `double` | [in] observed Az, HA or RA (radians; Az is N=0,E=90) |
| `ob2` | `double` | [in] observed ZD or Dec (radians) |
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] UT1-UTC (seconds, Note 5) |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 6) |
| `phi` | `double` | [in] geodetic latitude (radians, Note 6) |
| `hm` | `double` | [in] height above the ellipsoid (meters, Notes 6,8) |
| `xp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] polar motion coordinates (radians, Note 7) (argument 2 of the source group `xp, yp`). |
| `phpa` | `double` | [in] pressure at the observer (hPa = mB, Note 8) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers, Note 9) |
| `ri` | `@double` | [out] CIRS right ascension (CIO-based, radians) |
| `di` | `@double` | [out] CIRS declination (radians) |

**LMX result type:** `int`.

```c
int eraAtoi13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * ri , double * di )
```

**Native result:** `int`.

**Call shape [`eraAtoi13`](../astro.lm2#L706):**

```lm2
astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atoi13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-4)

Source: [erfa.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146) · [atoi13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L35) · [atoi13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L23) · [atoi13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L24) · [atoi13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L26) · [atoi13.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L19) · [atoi13.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L20) · [atoi13.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L25) · [atoi13.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L28) · [atoi13.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L30) · [atoi13.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L34) · [atoi13.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L29) · [atoi13.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L18) · [atoi13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L21) · [atoi13.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L22) · [atoi13.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L31) · [atoi13.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L27)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d852a2cf08b186c0"></a>
## `eraAtoiq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const_char_ptr` | [in] type of coordinates: "R", "H" or "A" |
| `ob1` | `double` | [in] observed Az, HA or RA (radians; Az is N=0,E=90) |
| `ob2` | `double` | [in] observed ZD or Dec (radians) |
| `astrom` | `@eraASTROM` | [in] star-independent astrometry parameters: |
| `ri` | `@double` | [out] CIRS right ascension (CIO-based, radians) |
| `di` | `@double` | [out] CIRS declination (radians) |

```c
void eraAtoiq ( const char * type , double ob1 , double ob2 , eraASTROM * astrom , double * ri , double * di )
```

**Native result:** `void`.

**Call shape [`eraAtoiq`](../astro.lm2#L725):**

```lm2
astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [atoiq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-3)

Source: [erfa.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151) · [atoiq.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L23) · [atoiq.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L43) · [atoiq.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L21) · [atoiq.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L22) · [atoiq.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L42) · [atoiq.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1382de5cd58da2b9"></a>
## `eraBi00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpsibi` | `@double` | [out] longitude corrections |
| `depsbi` | `@double` | [out] obliquity corrections |
| `dra` | `@double` | [out] the ICRS RA of the J2000.0 mean equinox |

```c
void eraBi00 ( double * dpsibi , double * depsbi , double * dra )
```

Astronomy/PrecNutPolar

**Native result:** `void`.

**Call shape [`eraBi00`](../astro.lm2#L3816):**

```lm2
astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bi00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=en#line-4)

Source: [erfa.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L194) · [erfa.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195) · [bi00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bi00.c#L15) · [bi00.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bi00.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0f1392ca24809929"></a>
## `eraBp00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |

```c
void eraBp00 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraBp00`](../astro.lm2#L1603):**

```lm2
astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-4)

Source: [erfa.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196) · [bp00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp00.c#L14) · [bp00.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp00.c#L17) · [bp00.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp00.c#L19) · [bp00.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp00.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cae8a0298ff8d917"></a>
## `eraBp06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |

```c
void eraBp06 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraBp06`](../astro.lm2#L1612):**

```lm2
astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bp06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-4)

Source: [erfa.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198) · [bp06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp06.c#L14) · [bp06.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp06.c#L17) · [bp06.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp06.c#L19) · [bp06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp06.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e6cd1feb1ba521aa"></a>
## `eraBpn2xy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rbpn` | `double_array_3_by_3_parameter` | [in] celestial-to-true matrix |
| `x` | `@double` | [out] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |

```c
void eraBpn2xy ( double rbpn [ 3 ] [ 3 ] , double * x , double * y )
```

**Native result:** `void`.

**Call shape [`eraBpn2xy`](../astro.lm2#L983):**

```lm2
astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bpn2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-3)

Source: [erfa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200) · [bpn2xy.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bpn2xy.c#L13) · [bpn2xy.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bpn2xy.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0d6bcb59a4b60397"></a>
## `eraC2i00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2i00a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i00a`](../astro.lm2#L1476):**

```lm2
astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2i00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-3)

Source: [erfa.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201) · [c2i00a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00a.c#L13) · [c2i00a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00a.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b926a4079219f0dd"></a>
## `eraC2i00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2i00b ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i00b`](../astro.lm2#L1483):**

```lm2
astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2i00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-3)

Source: [erfa.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202) · [c2i00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00b.c#L13) · [c2i00b.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00b.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a604c98d74210608"></a>
## `eraC2i06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2i06a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i06a`](../astro.lm2#L1490):**

```lm2
astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2i06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-3)

Source: [erfa.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203) · [c2i06a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i06a.c#L13) · [c2i06a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i06a.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eefcf8047ca96e1b"></a>
## `eraC2ibpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `double_array_3_by_3_parameter` | [in] celestial-to-true matrix |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2ibpn ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ibpn`](../astro.lm2#L1586):**

```lm2
astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2ibpn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-3)

Source: [erfa.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204) · [c2ibpn.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ibpn.c#L14) · [c2ibpn.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ibpn.c#L15) · [c2ibpn.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ibpn.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bd77b5e2a75decb6"></a>
## `eraC2ixy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `double` | [in] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2ixy ( double date1 , double date2 , double x , double y , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ixy`](../astro.lm2#L1753):**

```lm2
astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2ixy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-3)

Source: [erfa.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206) · [c2ixy.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixy.c#L14) · [c2ixy.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixy.c#L18) · [c2ixy.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixy.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3985e7f0805b1e70"></a>
## `eraC2ixys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | [in] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `s` | `double` | [in] the CIO locator s |
| `rc2i` | `double_array_3_by_3_parameter` | [out] celestial-to-intermediate matrix |

```c
void eraC2ixys ( double x , double y , double s , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ixys`](../astro.lm2#L1707):**

```lm2
astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2ixys.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-3)

Source: [erfa.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208) · [c2ixys.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixys.c#L17) · [c2ixys.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixys.c#L14) · [c2ixys.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixys.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e197142b743eb051"></a>
## `eraC2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector |
| `theta` | `@double` | [out] longitude angle (radians) |
| `phi` | `@double` | [out] latitude angle (radians) |

```c
void eraC2s ( double p [ 3 ] , double * theta , double * phi )
```

VectorMatrix/SphericalCartesian

**Native result:** `void`.

**Call shape [`eraC2s`](../astro.lm2#L1096):**

```lm2
astro\erfa\eraC2s(input_p input_theta input_phi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-3)

Source: [erfa.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L490) · [erfa.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491) · [c2s.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2s.c#L12) · [c2s.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2s.c#L16) · [c2s.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2s.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d026b92b33e5e607"></a>
## `eraC2t00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `xp` | `double` | [in] CIP coordinates (radians, Note 2) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] CIP coordinates (radians, Note 2) (argument 2 of the source group `xp, yp`). |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t00a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t00a`](../astro.lm2#L1869):**

```lm2
astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2t00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-3)

Source: [erfa.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209) · [c2t00a.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00a.c#L19) · [c2t00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00a.c#L14) · [c2t00a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00a.c#L15) · [c2t00a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00a.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_80cce4532c2f5aa0"></a>
## `eraC2t00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `xp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 2 of the source group `xp, yp`). |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t00b ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t00b`](../astro.lm2#L1880):**

```lm2
astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2t00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-3)

Source: [erfa.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211) · [c2t00b.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00b.c#L19) · [c2t00b.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00b.c#L14) · [c2t00b.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00b.c#L15) · [c2t00b.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00b.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_322d0f7f73d34ac8"></a>
## `eraC2t06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `xp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 2 of the source group `xp, yp`). |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t06a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t06a`](../astro.lm2#L1891):**

```lm2
astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2t06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-3)

Source: [erfa.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213) · [c2t06a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t06a.c#L20) · [c2t06a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t06a.c#L15) · [c2t06a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t06a.c#L16) · [c2t06a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t06a.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_20856b3514f7a915"></a>
## `eraC2tcio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc2i` | `double_array_3_by_3_parameter` | [in] celestial-to-intermediate matrix |
| `era` | `double` | [in] Earth rotation angle (radians) |
| `rpom` | `double_array_3_by_3_parameter` | [in] polar-motion matrix |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2tcio ( double rc2i [ 3 ] [ 3 ] , double era , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2tcio`](../astro.lm2#L970):**

```lm2
astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2tcio.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-3)

Source: [erfa.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215) · [c2tcio.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tcio.c#L16) · [c2tcio.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tcio.c#L15) · [c2tcio.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tcio.c#L20) · [c2tcio.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tcio.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffbb72c297b40898"></a>
## `eraC2teqx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rbpn` | `double_array_3_by_3_parameter` | [in] celestial-to-true matrix |
| `gst` | `double` | [in] Greenwich (apparent) Sidereal Time (radians) |
| `rpom` | `double_array_3_by_3_parameter` | [in] polar-motion matrix |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2teqx ( double rbpn [ 3 ] [ 3 ] , double gst , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2teqx`](../astro.lm2#L956):**

```lm2
astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2teqx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-3)

Source: [erfa.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217) · [c2teqx.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2teqx.c#L16) · [c2teqx.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2teqx.c#L15) · [c2teqx.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2teqx.c#L20) · [c2teqx.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2teqx.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8e722688b787874"></a>
## `eraC2tpe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `dpsi` | `double` | [in] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `double` | [in] nutation (argument 2 of the source group `dpsi, deps`). |
| `xp` | `double` | [in] coordinates of the pole (radians, Note 3) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 3) (argument 2 of the source group `xp, yp`). |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2tpe ( double tta , double ttb , double uta , double utb , double dpsi , double deps , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2tpe`](../astro.lm2#L1964):**

```lm2
astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2tpe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-3)

Source: [erfa.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219) · [c2tpe.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L17) · [c2tpe.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L21) · [c2tpe.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L15) · [c2tpe.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L16) · [c2tpe.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_aaa8b17238543440"></a>
## `eraC2txy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `x` | `double` | [in] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `xp` | `double` | [in] coordinates of the pole (radians, Note 3) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 3) (argument 2 of the source group `xp, yp`). |
| `rc2t` | `double_array_3_by_3_parameter` | [out] celestial-to-terrestrial matrix |

```c
void eraC2txy ( double tta , double ttb , double uta , double utb , double x , double y , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2txy`](../astro.lm2#L1988):**

```lm2
astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [c2txy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-3)

Source: [erfa.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222) · [c2txy.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L21) · [c2txy.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L15) · [c2txy.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L16) · [c2txy.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L17) · [c2txy.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d862494f7b336d95"></a>
## `eraCal2jd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iy` | `int` | [in] year in Gregorian calendar |
| `im` | `int` | [in] month in Gregorian calendar |
| `id` | `int` | [in] day in Gregorian calendar |
| `djm0` | `@double` | [out] MJD zero-point: always 2400000.5 |
| `djm` | `@double` | [out] Modified Julian Date for 0 hrs |

**LMX result type:** `int`.

```c
int eraCal2jd ( int iy , int im , int id , double * djm0 , double * djm )
```

Astronomy/Calendars

**Native result:** `int`.

**Call shape [`eraCal2jd`](../astro.lm2#L3739):**

```lm2
astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cal2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-4)

Source: [erfa.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L50) · [erfa.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51) · [cal2jd.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cal2jd.c#L17) · [cal2jd.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cal2jd.c#L16) · [cal2jd.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cal2jd.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f257df4a71838d8e"></a>
## `eraCp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector to be copied |
| `c` | `double_array_3_parameter` | [out] copy |

```c
void eraCp ( double p [ 3 ] , double c [ 3 ] )
```

VectorMatrix/CopyExtendExtract

**Native result:** `void`.

**Call shape [`eraCp`](../astro.lm2#L541):**

```lm2
astro\erfa\eraCp(input_p input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=en#line-3)

Source: [erfa.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L457) · [erfa.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458) · [cp.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cp.c#L15) · [cp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cp.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a7bf4f302bc16f0"></a>
## `eraCpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [in] position/velocity vector to be copied |
| `c` | `double_array_2_by_3_parameter` | [out] copy |

```c
void eraCpv ( double pv [ 2 ] [ 3 ] , double c [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraCpv`](../astro.lm2#L395):**

```lm2
astro\erfa\eraCpv(input_pv input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-3)

Source: [erfa.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459) · [cpv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cpv.c#L15) · [cpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cpv.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c4ddeb7a8f5c811"></a>
## `eraCr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix to be copied |
| `c` | `double_array_3_by_3_parameter` | [out] copy |

```c
void eraCr ( double r [ 3 ] [ 3 ] , double c [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraCr`](../astro.lm2#L451):**

```lm2
astro\erfa\eraCr(input_r input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-3)

Source: [erfa.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460) · [cr.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cr.c#L15) · [cr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cr.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_84563a7958ef2fa5"></a>
## `eraD2dtf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `const_char_ptr` | [in] time scale ID |
| `ndp` | `int` | [in] resolution |
| `d1` | `double` | [in] First part of time as a 2-part Julian Date; the date is `d1 + d2`. |
| `d2` | `double` | [in] Second part of time as a 2-part Julian Date; the date is `d1 + d2`. |
| `iy` | `@int` | [out] year in Gregorian calendar |
| `im` | `@int` | [out] month in Gregorian calendar |
| `id` | `@int` | [out] day in Gregorian calendar |
| `ihmsf` | `int_array_4_parameter` | [out] hours, minutes, seconds, fraction |

**LMX result type:** `int`.

```c
int eraD2dtf ( const char * scale , int ndp , double d1 , double d2 , int * iy , int * im , int * id , int ihmsf [ 4 ] )
```

Astronomy/Timescales

**Native result:** `int`.

**Call shape [`eraD2dtf`](../astro.lm2#L750):**

```lm2
astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [d2dtf.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-5)

Source: [erfa.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L390) · [erfa.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391) · [d2dtf.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2dtf.c#L18) · [d2dtf.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2dtf.c#L21) · [d2dtf.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2dtf.c#L22) · [d2dtf.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2dtf.c#L17) · [d2dtf.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2dtf.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cc8390b8546f6d6f"></a>
## `eraD2tf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `days` | `double` | [in] interval in days |
| `sign` | `@char` | [out] '+' or '-' |
| `ihmsf` | `int_array_4_parameter` | [out] hours, minutes, seconds, fraction |

```c
void eraD2tf ( int ndp , double days , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Call shape [`eraD2tf`](../astro.lm2#L3685):**

```lm2
astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [d2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-4)

Source: [erfa.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448) · [d2tf.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2tf.c#L14) · [d2tf.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2tf.c#L18) · [d2tf.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2tf.c#L13) · [d2tf.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2tf.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1672d6a71f0d69de"></a>
## `eraDat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iy` | `int` | [in] UTC: year (Notes 1 and 2) |
| `im` | `int` | [in] month |
| `id` | `int` | [in] day (Notes 2 and 3) |
| `fd` | `double` | [in] fraction of day |
| `deltat` | `@double` | [out] TAI minus UTC, seconds |

**LMX result type:** `int`.

```c
int eraDat ( int iy , int im , int id , double fd , double * deltat )
```

**Native result:** `int`.

**Call shape [`eraDat`](../astro.lm2#L3720):**

```lm2
astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dat.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-4)

Source: [erfa.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393) · [dat.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L51) · [dat.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L48) · [dat.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L47) · [dat.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L46) · [dat.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_491474806ca8e7d9"></a>
## `eraDtdb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] date, TDB (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] date, TDB (argument 2 of the source group `date1, date2`). |
| `ut` | `double` | [in] universal time (UT1, fraction of one day) |
| `elong` | `double` | [in] longitude (east positive, radians) |
| `u` | `double` | [in] distance from Earth spin axis (km) |
| `v` | `double` | [in] distance north of equatorial plane (km) |

**LMX result type:** `double`.

```c
double eraDtdb ( double date1 , double date2 , double ut , double elong , double u , double v )
```

**Native result:** `double`.

**Call shape [`eraDtdb`](../astro.lm2#L152):**

```lm2
astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-4)

Source: [erfa.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394) · [dtdb.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L45) · [dtdb.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L47) · [dtdb.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L48) · [dtdb.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L46) · [dtdb.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14e353024bc3ffa7"></a>
## `eraDtf2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `const_char_ptr` | [in] time scale ID |
| `iy` | `int` | [in] year in Gregorian calendar |
| `im` | `int` | [in] month in Gregorian calendar |
| `id` | `int` | [in] day in Gregorian calendar |
| `ihr` | `int` | [in] hour |
| `imn` | `int` | [in] minute |
| `sec` | `double` | [in] seconds |
| `d1` | `@double` | [out] First part of 2-part Julian Date; the date is `d1 + d2`. |
| `d2` | `@double` | [out] Second part of 2-part Julian Date; the date is `d1 + d2`. |

**LMX result type:** `int`.

```c
int eraDtf2d ( const char * scale , int iy , int im , int id , int ihr , int imn , double sec , double * d1 , double * d2 )
```

**Native result:** `int`.

**Call shape [`eraDtf2d`](../astro.lm2#L776):**

```lm2
astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dtf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-5)

Source: [erfa.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396) · [dtf2d.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L23) · [dtf2d.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L18) · [dtf2d.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L19) · [dtf2d.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L17) · [dtf2d.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5795082fb0d9b156"></a>
## `eraEceq06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `dl` | `double` | [in] ecliptic longitude (radians) |
| `db` | `double` | [in] ecliptic latitude (radians) |
| `dr` | `@double` | [out] ICRS right ascension (radians) |
| `dd` | `@double` | [out] ICRS declination (radians) |

```c
void eraEceq06 ( double date1 , double date2 , double dl , double db , double * dr , double * dd )
```

Astronomy/EclipticCoordinates

**Native result:** `void`.

**Call shape [`eraEceq06`](../astro.lm2#L2593):**

```lm2
astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eceq06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-3)

Source: [erfa.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L365) · [erfa.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366) · [eceq06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eceq06.c#L14) · [eceq06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eceq06.c#L15) · [eceq06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eceq06.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a140c0a9261f6966"></a>
## `eraEcm06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `rm` | `double_array_3_by_3_parameter` | [out] ICRS to ecliptic rotation matrix |

```c
void eraEcm06 ( double date1 , double date2 , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraEcm06`](../astro.lm2#L1502):**

```lm2
astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ecm06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-3)

Source: [erfa.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368) · [ecm06.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ecm06.c#L12) · [ecm06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ecm06.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22796729158b9a98"></a>
## `eraEe00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `epsa` | `double` | [in] mean obliquity |
| `dpsi` | `double` | [in] nutation in longitude |

**LMX result type:** `double`.

```c
double eraEe00 ( double date1 , double date2 , double epsa , double dpsi )
```

Astronomy/RotationAndTime

**Native result:** `double`.

**Call shape [`eraEe00`](../astro.lm2#L133):**

```lm2
astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ee00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-3)

Source: [erfa.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L303) · [erfa.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304) · [ee00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00.c#L13) · [ee00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00.c#L15) · [ee00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7b97cc4d4fbe88d2"></a>
## `eraEe00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraEe00a ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEe00a`](../astro.lm2#L51):**

```lm2
astro\erfa\eraEe00a(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ee00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=en#line-3)

Source: [erfa.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305) · [ee00a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00a.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_15fdbada9272dd7e"></a>
## `eraEe00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraEe00b ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEe00b`](../astro.lm2#L57):**

```lm2
astro\erfa\eraEe00b(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ee00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=en#line-3)

Source: [erfa.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306) · [ee00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00b.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_886720143bbb84d1"></a>
## `eraEe06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraEe06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEe06a`](../astro.lm2#L63):**

```lm2
astro\erfa\eraEe06a(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ee06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=en#line-3)

Source: [erfa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307) · [ee06a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee06a.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_168114aa60da3dfd"></a>
## `eraEect00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraEect00 ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEect00`](../astro.lm2#L69):**

```lm2
astro\erfa\eraEect00(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eect00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=en#line-4)

Source: [erfa.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308) · [eect00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eect00.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c754ba51202fdf5"></a>
## `eraEform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] ellipsoid identifier |
| `a` | `@double` | [out] equatorial radius (meters, Note 2) |
| `f` | `@double` | [out] flattening |

**LMX result type:** `int`.

```c
int eraEform ( int n , double * a , double * f )
```

Astronomy/GeodeticGeocentric

**Native result:** `int`.

**Call shape [`eraEform`](../astro.lm2#L3754):**

```lm2
astro\erfa\eraEform(input_n input_a input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eform.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-4)

Source: [erfa.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L379) · [erfa.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380) · [eform.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eform.c#L16) · [eform.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eform.c#L17) · [eform.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eform.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e5bb57e8fb25c33c"></a>
## `eraEo06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraEo06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEo06a`](../astro.lm2#L75):**

```lm2
astro\erfa\eraEo06a(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eo06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=en#line-3)

Source: [erfa.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225) · [eo06a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eo06a.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c424759edced09b1"></a>
## `eraEors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rnpb` | `double_array_3_by_3_parameter` | [in] classical nutation x precession x bias matrix |
| `s` | `double` | [in] the quantity s (the CIO locator) in radians |

**LMX result type:** `double`.

```c
double eraEors ( double rnpb [ 3 ] [ 3 ] , double s )
```

**Native result:** `double`.

**Call shape [`eraEors`](../astro.lm2#L868):**

```lm2
astro\erfa\eraEors(input_rnpb input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-3)

Source: [erfa.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226) · [eors.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eors.c#L13) · [eors.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eors.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cff463e139ba6d73"></a>
## `eraEpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dj1` | `double` | [in] Julian Date (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] Julian Date (argument 2 of the source group `dj1, dj2`). |

**LMX result type:** `double`.

```c
double eraEpb ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Call shape [`eraEpb`](../astro.lm2#L186):**

```lm2
astro\erfa\eraEpb(input_dj1 input_dj2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [epb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=en#line-4)

Source: [erfa.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52) · [epb.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1e81448e2b4dbbc3"></a>
## `eraEpb2jd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epb` | `double` | [in] Besselian Epoch (e.g. 1957.3) |
| `djm0` | `@double` | [out] MJD zero-point: always 2400000.5 |
| `djm` | `@double` | [out] Modified Julian Date |

```c
void eraEpb2jd ( double epb , double * djm0 , double * djm )
```

**Native result:** `void`.

**Call shape [`eraEpb2jd`](../astro.lm2#L3566):**

```lm2
astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [epb2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-4)

Source: [erfa.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53) · [epb2jd.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb2jd.c#L17) · [epb2jd.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb2jd.c#L16) · [epb2jd.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb2jd.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2d019c8fcddcccef"></a>
## `eraEpj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dj1` | `double` | [in] Julian Date (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] Julian Date (argument 2 of the source group `dj1, dj2`). |

**LMX result type:** `double`.

```c
double eraEpj ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Call shape [`eraEpj`](../astro.lm2#L192):**

```lm2
astro\erfa\eraEpj(input_dj1 input_dj2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [epj.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=en#line-4)

Source: [erfa.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54) · [epj.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6020d808bfe2a7d3"></a>
## `eraEpj2jd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian Epoch (e.g. 1996.8) |
| `djm0` | `@double` | [out] MJD zero-point: always 2400000.5 |
| `djm` | `@double` | [out] Modified Julian Date |

```c
void eraEpj2jd ( double epj , double * djm0 , double * djm )
```

**Native result:** `void`.

**Call shape [`eraEpj2jd`](../astro.lm2#L3578):**

```lm2
astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [epj2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-4)

Source: [erfa.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55) · [epj2jd.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj2jd.c#L17) · [epj2jd.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj2jd.c#L16) · [epj2jd.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj2jd.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a181ee2fab5178d3"></a>
## `eraEpv00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `pvh` | `double_array_2_by_3_parameter` | [out] heliocentric Earth position/velocity |
| `pvb` | `double_array_2_by_3_parameter` | [out] barycentric Earth position/velocity |

**LMX result type:** `int`.

```c
int eraEpv00 ( double date1 , double date2 , double pvh [ 2 ] [ 3 ] , double pvb [ 2 ] [ 3 ] )
```

Astronomy/Ephemerides

**Native result:** `int`.

**Call shape [`eraEpv00`](../astro.lm2#L1315):**

```lm2
astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [epv00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-4)

Source: [erfa.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L172) · [erfa.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173) · [epv00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epv00.c#L15) · [epv00.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epv00.c#L19) · [epv00.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epv00.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22ac651c50c352a5"></a>
## `eraEqec06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `dr` | `double` | [in] ICRS right ascension (radians) |
| `dd` | `double` | [in] ICRS declination (radians) |
| `dl` | `@double` | [out] ecliptic longitude (radians) |
| `db` | `@double` | [out] ecliptic latitude (radians) |

```c
void eraEqec06 ( double date1 , double date2 , double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Call shape [`eraEqec06`](../astro.lm2#L2611):**

```lm2
astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eqec06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-3)

Source: [erfa.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369) · [eqec06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqec06.c#L15) · [eqec06.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqec06.c#L19) · [eqec06.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqec06.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9de21b86113e84d5"></a>
## `eraEqeq94`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |

**LMX result type:** `double`.

```c
double eraEqeq94 ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraEqeq94`](../astro.lm2#L81):**

```lm2
astro\erfa\eraEqeq94(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [eqeq94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=en#line-4)

Source: [erfa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309) · [eqeq94.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqeq94.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0dc6ed437c19e835"></a>
## `eraEra00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dj1` | `double` | [in] First part of UT1 as a 2-part Julian Date (see note); the date is `dj1 + dj2`. |
| `dj2` | `double` | [in] Second part of UT1 as a 2-part Julian Date (see note); the date is `dj1 + dj2`. |

**LMX result type:** `double`.

```c
double eraEra00 ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Call shape [`eraEra00`](../astro.lm2#L198):**

```lm2
astro\erfa\eraEra00(input_dj1 input_dj2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [era00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=en#line-4)

Source: [erfa.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310) · [era00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/era00.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22047e155dbb40be"></a>
## `eraFad03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFad03 ( double t )
```

Astronomy/FundamentalArgs

**Native result:** `double`.

**Call shape [`eraFad03`](../astro.lm2#L227):**

```lm2
astro\erfa\eraFad03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fad03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=en#line-4)

Source: [erfa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L178) · [erfa.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179) · [fad03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fad03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5bf2fc2cec699fa1"></a>
## `eraFae03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFae03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFae03`](../astro.lm2#L232):**

```lm2
astro\erfa\eraFae03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fae03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=en#line-4)

Source: [erfa.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180) · [fae03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fae03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5f8c48e8a8d6b6e7"></a>
## `eraFaf03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFaf03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFaf03`](../astro.lm2#L237):**

```lm2
astro\erfa\eraFaf03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [faf03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=en#line-4)

Source: [erfa.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181) · [faf03.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faf03.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eb8db714fce43f5c"></a>
## `eraFaju03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFaju03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFaju03`](../astro.lm2#L242):**

```lm2
astro\erfa\eraFaju03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [faju03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=en#line-4)

Source: [erfa.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182) · [faju03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faju03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d3fbc4ea010dd6ef"></a>
## `eraFal03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFal03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFal03`](../astro.lm2#L247):**

```lm2
astro\erfa\eraFal03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fal03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=en#line-4)

Source: [erfa.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183) · [fal03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fal03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_464f30d393b4fe0d"></a>
## `eraFalp03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFalp03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFalp03`](../astro.lm2#L252):**

```lm2
astro\erfa\eraFalp03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [falp03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=en#line-4)

Source: [erfa.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184) · [falp03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/falp03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3356a2b1cb73824a"></a>
## `eraFama03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFama03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFama03`](../astro.lm2#L257):**

```lm2
astro\erfa\eraFama03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fama03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=en#line-4)

Source: [erfa.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185) · [fama03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fama03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d240f645b1163ca6"></a>
## `eraFame03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFame03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFame03`](../astro.lm2#L262):**

```lm2
astro\erfa\eraFame03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fame03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=en#line-4)

Source: [erfa.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186) · [fame03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fame03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff8d4cffa8328b35"></a>
## `eraFane03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFane03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFane03`](../astro.lm2#L267):**

```lm2
astro\erfa\eraFane03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fane03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=en#line-4)

Source: [erfa.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187) · [fane03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fane03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b61a57aed52c8178"></a>
## `eraFaom03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFaom03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFaom03`](../astro.lm2#L272):**

```lm2
astro\erfa\eraFaom03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [faom03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=en#line-4)

Source: [erfa.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188) · [faom03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faom03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_655d1eda1c937779"></a>
## `eraFapa03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFapa03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFapa03`](../astro.lm2#L277):**

```lm2
astro\erfa\eraFapa03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fapa03.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=en#line-3)

Source: [erfa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189) · [fapa03.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fapa03.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fb7d125a0bace9bc"></a>
## `eraFasa03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFasa03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFasa03`](../astro.lm2#L282):**

```lm2
astro\erfa\eraFasa03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fasa03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=en#line-4)

Source: [erfa.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190) · [fasa03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fasa03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a40e58ed44e8337f"></a>
## `eraFaur03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFaur03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFaur03`](../astro.lm2#L287):**

```lm2
astro\erfa\eraFaur03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [faur03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=en#line-4)

Source: [erfa.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191) · [faur03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faur03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a61f8622bd5a590f"></a>
## `eraFave03`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFave03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFave03`](../astro.lm2#L292):**

```lm2
astro\erfa\eraFave03(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fave03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=en#line-4)

Source: [erfa.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192) · [fave03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fave03.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_80a86ba93eaa0b89"></a>
## `eraFk425`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1950` | `double` | [in] B1950.0 RA (rad) (all B1950.0, FK4) |
| `d1950` | `double` | [in] B1950.0 Dec (rad) (all B1950.0, FK4) |
| `dr1950` | `double` | [in] B1950.0 proper motions (rad/trop.yr) (all B1950.0, FK4) (argument 1 of the source group `dr1950, dd1950`). |
| `dd1950` | `double` | [in] B1950.0 proper motions (rad/trop.yr) (all B1950.0, FK4) (argument 2 of the source group `dr1950, dd1950`). |
| `p1950` | `double` | [in] parallax (arcsec) (all B1950.0, FK4) |
| `v1950` | `double` | [in] radial velocity (km/s, +ve = moving away) (all B1950.0, FK4) |
| `r2000` | `@double` | [out] J2000.0 RA (rad) (all J2000.0, FK5) |
| `d2000` | `@double` | [out] J2000.0 Dec (rad) (all J2000.0, FK5) |
| `dr2000` | `@double` | [out] J2000.0 proper motions (rad/Jul.yr) (all J2000.0, FK5) (argument 1 of the source group `dr2000, dd2000`). |
| `dd2000` | `@double` | [out] J2000.0 proper motions (rad/Jul.yr) (all J2000.0, FK5) (argument 2 of the source group `dr2000, dd2000`). |
| `p2000` | `@double` | [out] parallax (arcsec) (all J2000.0, FK5) |
| `v2000` | `@double` | [out] radial velocity (km/s, +ve = moving away) (all J2000.0, FK5) |

```c
void eraFk425 ( double r1950 , double d1950 , double dr1950 , double dd1950 , double p1950 , double v1950 , double * r2000 , double * d2000 , double * dr2000 , double * dd2000 , double * p2000 , double * v2000 )
```

Astronomy/StarCatalogs

**Native result:** `void`.

**Call shape [`eraFk425`](../astro.lm2#L2339):**

```lm2
astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk425.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-4)

Source: [erfa.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L328) · [erfa.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329) · [fk425.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L21) · [fk425.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L27) · [fk425.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L22) · [fk425.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L28) · [fk425.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L23) · [fk425.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L29) · [fk425.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L24) · [fk425.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk425.c#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b68a9880a1b134c6"></a>
## `eraFk45z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1950` | `double` | [in] B1950.0 FK4 RA at epoch (rad) |
| `d1950` | `double` | [in] B1950.0 FK4 Dec at epoch (rad) |
| `bepoch` | `double` | [in] Besselian epoch (e.g. 1979.3) |
| `r2000` | `@double` | [out] J2000.0 FK5 RA (rad) |
| `d2000` | `@double` | [out] J2000.0 FK5 Dec (rad) |

```c
void eraFk45z ( double r1950 , double d1950 , double bepoch , double * r2000 , double * d2000 )
```

**Native result:** `void`.

**Call shape [`eraFk45z`](../astro.lm2#L2857):**

```lm2
astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk45z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-4)

Source: [erfa.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335) · [fk45z.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk45z.c#L23) · [fk45z.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk45z.c#L22) · [fk45z.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk45z.c#L26)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cdacf2dd329e4716"></a>
## `eraFk524`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r2000` | `double` | [in] J2000.0 RA (rad) (all J2000.0, FK5) |
| `d2000` | `double` | [in] J2000.0 Dec (rad) (all J2000.0, FK5) |
| `dr2000` | `double` | [in] J2000.0 proper motions (rad/Jul.yr) (all J2000.0, FK5) (argument 1 of the source group `dr2000, dd2000`). |
| `dd2000` | `double` | [in] J2000.0 proper motions (rad/Jul.yr) (all J2000.0, FK5) (argument 2 of the source group `dr2000, dd2000`). |
| `p2000` | `double` | [in] parallax (arcsec) (all J2000.0, FK5) |
| `v2000` | `double` | [in] radial velocity (km/s, +ve = moving away) (all J2000.0, FK5) |
| `r1950` | `@double` | [out] B1950.0 RA (rad) (all B1950.0, FK4) |
| `d1950` | `@double` | [out] B1950.0 Dec (rad) (all B1950.0, FK4) |
| `dr1950` | `@double` | [out] B1950.0 proper motions (rad/trop.yr) (all B1950.0, FK4) (argument 1 of the source group `dr1950, dd1950`). |
| `dd1950` | `@double` | [out] B1950.0 proper motions (rad/trop.yr) (all B1950.0, FK4) (argument 2 of the source group `dr1950, dd1950`). |
| `p1950` | `@double` | [out] parallax (arcsec) (all B1950.0, FK4) |
| `v1950` | `@double` | [out] radial velocity (km/s, +ve = moving away) (all B1950.0, FK4) |

```c
void eraFk524 ( double r2000 , double d2000 , double dr2000 , double dd2000 , double p2000 , double v2000 , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 , double * p1950 , double * v1950 )
```

**Native result:** `void`.

**Call shape [`eraFk524`](../astro.lm2#L2373):**

```lm2
astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk524.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-4)

Source: [erfa.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337) · [fk524.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L24) · [fk524.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L18) · [fk524.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L25) · [fk524.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L19) · [fk524.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L26) · [fk524.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L20) · [fk524.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L27) · [fk524.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_aedb50d0e2d979ca"></a>
## `eraFk52h`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r5` | `double` | [in] RA (radians) |
| `d5` | `double` | [in] Dec (radians) |
| `dr5` | `double` | [in] proper motion in RA (dRA/dt, rad/Jyear) |
| `dd5` | `double` | [in] proper motion in Dec (dDec/dt, rad/Jyear) |
| `px5` | `double` | [in] parallax (arcsec) |
| `rv5` | `double` | [in] radial velocity (km/s, positive = receding) |
| `rh` | `@double` | [out] RA (radians) |
| `dh` | `@double` | [out] Dec (radians) |
| `drh` | `@double` | [out] proper motion in RA (dRA/dt, rad/Jyear) |
| `ddh` | `@double` | [out] proper motion in Dec (dDec/dt, rad/Jyear) |
| `pxh` | `@double` | [out] parallax (arcsec) |
| `rvh` | `@double` | [out] radial velocity (km/s, positive = receding) |

```c
void eraFk52h ( double r5 , double d5 , double dr5 , double dd5 , double px5 , double rv5 , double * rh , double * dh , double * drh , double * ddh , double * pxh , double * rvh )
```

**Native result:** `void`.

**Call shape [`eraFk52h`](../astro.lm2#L2403):**

```lm2
astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk52h.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-3)

Source: [erfa.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343) · [fk52h.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L16) · [fk52h.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L18) · [fk52h.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L26) · [fk52h.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L24) · [fk52h.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L17) · [fk52h.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L25) · [fk52h.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L19) · [fk52h.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L27) · [fk52h.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L15) · [fk52h.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L23) · [fk52h.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L20) · [fk52h.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_61666c86b501ed2e"></a>
## `eraFk54z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r2000` | `double` | [in] J2000.0 FK5 RA (rad) |
| `d2000` | `double` | [in] J2000.0 FK5 Dec (rad) |
| `bepoch` | `double` | [in] Besselian epoch (e.g. 1950.0) |
| `r1950` | `@double` | [out] B1950.0 FK4 RA (rad) at epoch BEPOCH |
| `d1950` | `@double` | [out] B1950.0 FK4 Dec (rad) at epoch BEPOCH |
| `dr1950` | `@double` | [out] B1950.0 FK4 proper motions (rad/trop.yr) (argument 1 of the source group `dr1950, dd1950`). |
| `dd1950` | `@double` | [out] B1950.0 FK4 proper motions (rad/trop.yr) (argument 2 of the source group `dr1950, dd1950`). |

```c
void eraFk54z ( double r2000 , double d2000 , double bepoch , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 )
```

**Native result:** `void`.

**Call shape [`eraFk54z`](../astro.lm2#L3016):**

```lm2
astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk54z.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-3)

Source: [erfa.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347) · [fk54z.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk54z.c#L16) · [fk54z.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk54z.c#L19) · [fk54z.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk54z.c#L15) · [fk54z.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk54z.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e7131031ffefe61"></a>
## `eraFk5hip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r5h` | `double_array_3_by_3_parameter` | [out] r-matrix: FK5 rotation wrt Hipparcos |
| `s5h` | `double_array_3_parameter` | [out] r-vector: FK5 spin wrt Hipparcos |

```c
void eraFk5hip ( double r5h [ 3 ] [ 3 ] , double s5h [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraFk5hip`](../astro.lm2#L904):**

```lm2
astro\erfa\eraFk5hip(input_r5h input_s5h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk5hip.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-4)

Source: [erfa.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350) · [fk5hip.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hip.c#L13) · [fk5hip.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hip.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9e7dcf4d5f6e6ec4"></a>
## `eraFk5hz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r5` | `double` | [in] FK5 RA (radians), equinox J2000.0, at date |
| `d5` | `double` | [in] FK5 Dec (radians), equinox J2000.0, at date |
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `rh` | `@double` | [out] Hipparcos RA (radians) |
| `dh` | `@double` | [out] Hipparcos Dec (radians) |

```c
void eraFk5hz ( double r5 , double d5 , double date1 , double date2 , double * rh , double * dh )
```

**Native result:** `void`.

**Call shape [`eraFk5hz`](../astro.lm2#L2665):**

```lm2
astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fk5hz.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-4)

Source: [erfa.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351) · [fk5hz.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L16) · [fk5hz.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L17) · [fk5hz.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L21) · [fk5hz.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L15) · [fk5hz.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4309205f39b217ca"></a>
## `eraFw2m`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gamb` | `double` | [in] F-W angle gamma_bar (radians) |
| `phib` | `double` | [in] F-W angle phi_bar (radians) |
| `psi` | `double` | [in] F-W angle psi (radians) |
| `eps` | `double` | [in] F-W angle epsilon (radians) |
| `r` | `double_array_3_by_3_parameter` | [out] rotation matrix |

```c
void eraFw2m ( double gamb , double phib , double psi , double eps , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraFw2m`](../astro.lm2#L1769):**

```lm2
astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fw2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-3)

Source: [erfa.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227) · [fw2m.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L16) · [fw2m.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L13) · [fw2m.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L14) · [fw2m.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L15) · [fw2m.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_61da7f64009d3585"></a>
## `eraFw2xy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gamb` | `double` | [in] F-W angle gamma_bar (radians) |
| `phib` | `double` | [in] F-W angle phi_bar (radians) |
| `psi` | `double` | [in] F-W angle psi (radians) |
| `eps` | `double` | [in] F-W angle epsilon (radians) |
| `x` | `@double` | [out] CIP unit vector X,Y (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] CIP unit vector X,Y (argument 2 of the source group `x, y`). |

```c
void eraFw2xy ( double gamb , double phib , double psi , double eps , double * x , double * y )
```

**Native result:** `void`.

**Call shape [`eraFw2xy`](../astro.lm2#L2629):**

```lm2
astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fw2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-3)

Source: [erfa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229) · [fw2xy.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L16) · [fw2xy.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L13) · [fw2xy.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L14) · [fw2xy.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L15) · [fw2xy.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8a89ac616fdf1860"></a>
## `eraG2icrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dl` | `double` | [in] Galactic longitude (radians) |
| `db` | `double` | [in] Galactic latitude (radians) |
| `dr` | `@double` | [out] ICRS right ascension (radians) |
| `dd` | `@double` | [out] ICRS declination (radians) |

```c
void eraG2icrs ( double dl , double db , double * dr , double * dd )
```

Astronomy/GalacticCoordinates

**Native result:** `void`.

**Call shape [`eraG2icrs`](../astro.lm2#L3114):**

```lm2
astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [g2icrs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-4)

Source: [erfa.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L375) · [erfa.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376) · [g2icrs.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/g2icrs.c#L14) · [g2icrs.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/g2icrs.c#L18) · [g2icrs.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/g2icrs.c#L13) · [g2icrs.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/g2icrs.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9319bd88f71867a4"></a>
## `eraGc2gd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] ellipsoid identifier |
| `xyz` | `double_array_3_parameter` | [in] geocentric vector |
| `elong` | `@double` | [out] longitude (radians, east +ve, Note 3) |
| `phi` | `@double` | [out] latitude (geodetic, radians, Note 3) |
| `height` | `@double` | [out] height above ellipsoid (geodetic, Notes 2,3) |

**LMX result type:** `int`.

```c
int eraGc2gd ( int n , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Native result:** `int`.

**Call shape [`eraGc2gd`](../astro.lm2#L3607):**

```lm2
astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gc2gd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-4)

Source: [erfa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381) · [gc2gd.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L19) · [gc2gd.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L21) · [gc2gd.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L15) · [gc2gd.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L20) · [gc2gd.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38e80c6131081f35"></a>
## `eraGc2gde`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] equatorial radius |
| `f` | `double` | [in] flattening |
| `xyz` | `double_array_3_parameter` | [in] geocentric vector |
| `elong` | `@double` | [out] longitude (radians, east +ve) |
| `phi` | `@double` | [out] latitude (geodetic, radians) |
| `height` | `@double` | [out] height above ellipsoid (geodetic, Note 4) |

**LMX result type:** `int`.

```c
int eraGc2gde ( double a , double f , double xyz [ 3 ] , double * elong , double * phi , double * height )
```

**Native result:** `int`.

**Call shape [`eraGc2gde`](../astro.lm2#L1678):**

```lm2
astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gc2gde.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-4)

Source: [erfa.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383) · [gc2gde.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L15) · [gc2gde.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L20) · [gc2gde.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L16) · [gc2gde.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L22) · [gc2gde.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L21) · [gc2gde.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_001e11d2b327849b"></a>
## `eraGd2gc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] ellipsoid identifier |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 3) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 3) |
| `height` | `double` | [in] height above ellipsoid (geodetic, Notes 2,3) |
| `xyz` | `double_array_3_parameter` | [out] geocentric vector |

**LMX result type:** `int`.

```c
int eraGd2gc ( int n , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraGd2gc`](../astro.lm2#L3625):**

```lm2
astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gd2gc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-4)

Source: [erfa.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385) · [gd2gc.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L16) · [gd2gc.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L18) · [gd2gc.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L15) · [gd2gc.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L17) · [gd2gc.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8a269af365036b05"></a>
## `eraGd2gce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] equatorial radius |
| `f` | `double` | [in] flattening |
| `elong` | `double` | [in] longitude (radians, east +ve, Note 4) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 4) |
| `height` | `double` | [in] height above ellipsoid (geodetic, Notes 3,4) |
| `xyz` | `double_array_3_parameter` | [out] geocentric vector |

**LMX result type:** `int`.

```c
int eraGd2gce ( double a , double f , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraGd2gce`](../astro.lm2#L1806):**

```lm2
astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gd2gce.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-4)

Source: [erfa.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387) · [gd2gce.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L15) · [gd2gce.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L17) · [gd2gce.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L16) · [gd2gce.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L19) · [gd2gce.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L18) · [gd2gce.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8c0d5ac95784893"></a>
## `eraGetLeapSeconds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `leapseconds` | `@@eraLEAPSECOND` | [out] Array of year, month, TAI minus UTC |

**LMX result type:** `int`.

```c
int eraGetLeapSeconds ( eraLEAPSECOND * * leapseconds )
```

**Native result:** `int`.

**Call shape [`eraGetLeapSeconds`](../astro.lm2#L3826):**

```lm2
astro\erfa\eraGetLeapSeconds(input_leapseconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [erfadatextra.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-25)

Source: [erfaextra.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74) · [erfadatextra.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfadatextra.c#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_935565e21b67b9de"></a>
## `eraGmst00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |

**LMX result type:** `double`.

```c
double eraGmst00 ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Call shape [`eraGmst00`](../astro.lm2#L324):**

```lm2
astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gmst00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-4)

Source: [erfa.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311) · [gmst00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst00.c#L15) · [gmst00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst00.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_53e5e20ffcb5d3f3"></a>
## `eraGmst06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |

**LMX result type:** `double`.

```c
double eraGmst06 ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Call shape [`eraGmst06`](../astro.lm2#L332):**

```lm2
astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gmst06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-4)

Source: [erfa.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312) · [gmst06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst06.c#L14) · [gmst06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst06.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eda3c471c61a9754"></a>
## `eraGmst82`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dj1` | `double` | [in] UT1 Julian Date (see note) (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] UT1 Julian Date (see note) (argument 2 of the source group `dj1, dj2`). |

**LMX result type:** `double`.

```c
double eraGmst82 ( double dj1 , double dj2 )
```

**Native result:** `double`.

**Call shape [`eraGmst82`](../astro.lm2#L204):**

```lm2
astro\erfa\eraGmst82(input_dj1 input_dj2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gmst82.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=en#line-4)

Source: [erfa.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313) · [gmst82.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst82.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_20d4792532a4304b"></a>
## `eraGst00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |

**LMX result type:** `double`.

```c
double eraGst00a ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Call shape [`eraGst00a`](../astro.lm2#L340):**

```lm2
astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gst00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-3)

Source: [erfa.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314) · [gst00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst00a.c#L14) · [gst00a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst00a.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_36a43bea025a80f9"></a>
## `eraGst00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |

**LMX result type:** `double`.

```c
double eraGst00b ( double uta , double utb )
```

**Native result:** `double`.

**Call shape [`eraGst00b`](../astro.lm2#L303):**

```lm2
astro\erfa\eraGst00b(input_uta input_utb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gst00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=en#line-3)

Source: [erfa.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315) · [gst00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst00b.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a8489185266070a3"></a>
## `eraGst06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `rnpb` | `double_array_3_by_3_parameter` | [in] nutation x precession x bias matrix |

**LMX result type:** `double`.

```c
double eraGst06 ( double uta , double utb , double tta , double ttb , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraGst06`](../astro.lm2#L1786):**

```lm2
astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gst06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-3)

Source: [erfa.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316) · [gst06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06.c#L15) · [gst06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06.c#L14) · [gst06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7ff690c64216005a"></a>
## `eraGst06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `tta` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tta + ttb`. |
| `ttb` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tta + ttb`. |

**LMX result type:** `double`.

```c
double eraGst06a ( double uta , double utb , double tta , double ttb )
```

**Native result:** `double`.

**Call shape [`eraGst06a`](../astro.lm2#L348):**

```lm2
astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gst06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-3)

Source: [erfa.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318) · [gst06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06a.c#L14) · [gst06a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06a.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a1706a175bf5c7d5"></a>
## `eraGst94`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uta` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |
| `utb` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `uta + utb`. |

**LMX result type:** `double`.

```c
double eraGst94 ( double uta , double utb )
```

**Native result:** `double`.

**Call shape [`eraGst94`](../astro.lm2#L309):**

```lm2
astro\erfa\eraGst94(input_uta input_utb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gst94.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=en#line-3)

Source: [erfa.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319) · [gst94.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst94.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c42ee8ccb204c2c7"></a>
## `eraH2fk5`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rh` | `double` | [in] RA (radians) |
| `dh` | `double` | [in] Dec (radians) |
| `drh` | `double` | [in] proper motion in RA (dRA/dt, rad/Jyear) |
| `ddh` | `double` | [in] proper motion in Dec (dDec/dt, rad/Jyear) |
| `pxh` | `double` | [in] parallax (arcsec) |
| `rvh` | `double` | [in] radial velocity (km/s, positive = receding) |
| `r5` | `@double` | [out] RA (radians) |
| `d5` | `@double` | [out] Dec (radians) |
| `dr5` | `@double` | [out] proper motion in RA (dRA/dt, rad/Jyear) |
| `dd5` | `@double` | [out] proper motion in Dec (dDec/dt, rad/Jyear) |
| `px5` | `@double` | [out] parallax (arcsec) |
| `rv5` | `@double` | [out] radial velocity (km/s, positive = receding) |

```c
void eraH2fk5 ( double rh , double dh , double drh , double ddh , double pxh , double rvh , double * r5 , double * d5 , double * dr5 , double * dd5 , double * px5 , double * rv5 )
```

**Native result:** `void`.

**Call shape [`eraH2fk5`](../astro.lm2#L2433):**

```lm2
astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h2fk5.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-3)

Source: [erfa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353) · [h2fk5.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L24) · [h2fk5.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L26) · [h2fk5.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L18) · [h2fk5.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L16) · [h2fk5.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L25) · [h2fk5.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L17) · [h2fk5.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L27) · [h2fk5.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L19) · [h2fk5.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L23) · [h2fk5.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L15) · [h2fk5.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L28) · [h2fk5.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c1d9a23f88e92484"></a>
## `eraHd2ae`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ha` | `double` | [in] hour angle (local) (radians) |
| `dec` | `double` | [in] declination (radians) |
| `phi` | `double` | [in] site latitude (radians) |
| `az` | `@double` | [out] azimuth (radians) |
| `el` | `@double` | [out] altitude (informally, elevation) (radians) |

```c
void eraHd2ae ( double ha , double dec , double phi , double * az , double * el )
```

**Native result:** `void`.

**Call shape [`eraHd2ae`](../astro.lm2#L2841):**

```lm2
astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hd2ae.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-4)

Source: [erfa.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426) · [hd2ae.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L20) · [hd2ae.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L16) · [hd2ae.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L21) · [hd2ae.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L15) · [hd2ae.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ce86a33a043a00e4"></a>
## `eraHd2pa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ha` | `double` | [in] hour angle (radians) |
| `dec` | `double` | [in] declination (radians) |
| `phi` | `double` | [in] site latitude (radians) |

**LMX result type:** `double`.

```c
double eraHd2pa ( double ha , double dec , double phi )
```

**Native result:** `double`.

**Call shape [`eraHd2pa`](../astro.lm2#L217):**

```lm2
astro\erfa\eraHd2pa(input_ha input_dec input_phi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hd2pa.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-3)

Source: [erfa.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428) · [hd2pa.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2pa.c#L13) · [hd2pa.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2pa.c#L12) · [hd2pa.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2pa.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d9cf81620e119b33"></a>
## `eraHfk5z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rh` | `double` | [in] Hipparcos RA (radians) |
| `dh` | `double` | [in] Hipparcos Dec (radians) |
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `r5` | `@double` | [out] RA (radians) |
| `d5` | `@double` | [out] Dec (radians) |
| `dr5` | `@double` | [out] RA proper motion (rad/year, Note 4) |
| `dd5` | `@double` | [out] Dec proper motion (rad/year, Note 4) |

```c
void eraHfk5z ( double rh , double dh , double date1 , double date2 , double * r5 , double * d5 , double * dr5 , double * dd5 )
```

**Native result:** `void`.

**Call shape [`eraHfk5z`](../astro.lm2#L2747):**

```lm2
astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [hfk5z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-4)

Source: [erfa.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357) · [hfk5z.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L21) · [hfk5z.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L17) · [hfk5z.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L23) · [hfk5z.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L16) · [hfk5z.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L22) · [hfk5z.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L20) · [hfk5z.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d0f1c8dab6ba3b1b"></a>
## `eraIcrs2g`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dr` | `double` | [in] ICRS right ascension (radians) |
| `dd` | `double` | [in] ICRS declination (radians) |
| `dl` | `@double` | [out] Galactic longitude (radians) |
| `db` | `@double` | [out] Galactic latitude (radians) |

```c
void eraIcrs2g ( double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Call shape [`eraIcrs2g`](../astro.lm2#L3128):**

```lm2
astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [icrs2g.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-3)

Source: [erfa.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377) · [icrs2g.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/icrs2g.c#L17) · [icrs2g.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/icrs2g.c#L13) · [icrs2g.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/icrs2g.c#L16) · [icrs2g.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/icrs2g.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7448f064615586d6"></a>
## `eraIr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [out] r-matrix |

```c
void eraIr ( double r [ 3 ] [ 3 ] )
```

VectorMatrix/Initialization

**Native result:** `void`.

**Call shape [`eraIr`](../astro.lm2#L436):**

```lm2
astro\erfa\eraIr(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ir.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=en#line-3)

Source: [erfa.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L464) · [erfa.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465) · [ir.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ir.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_306e36455a585a81"></a>
## `eraJd2cal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dj1` | `double` | [in] Julian Date (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] Julian Date (argument 2 of the source group `dj1, dj2`). |
| `iy` | `@int` | [out] year |
| `im` | `@int` | [out] month |
| `id` | `@int` | [out] day |
| `fd` | `@double` | [out] fraction of day |

**LMX result type:** `int`.

```c
int eraJd2cal ( double dj1 , double dj2 , int * iy , int * im , int * id , double * fd )
```

**Native result:** `int`.

**Call shape [`eraJd2cal`](../astro.lm2#L3553):**

```lm2
astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [jd2cal.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-5)

Source: [erfa.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56) · [jd2cal.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L15) · [jd2cal.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L21) · [jd2cal.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L20) · [jd2cal.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L19) · [jd2cal.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9ddad21dc7040360"></a>
## `eraJdcalf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] number of decimal places of days in fraction |
| `dj1` | `double` | [in] dj1+dj2 = Julian Date (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] dj1+dj2 = Julian Date (argument 2 of the source group `dj1, dj2`). |
| `iymdf` | `int_array_4_parameter` | [out] year, month, day, fraction in Gregorian calendar |

**LMX result type:** `int`.

```c
int eraJdcalf ( int ndp , double dj1 , double dj2 , int iymdf [ 4 ] )
```

**Native result:** `int`.

**Call shape [`eraJdcalf`](../astro.lm2#L3641):**

```lm2
astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [jdcalf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-4)

Source: [erfa.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58) · [jdcalf.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jdcalf.c#L15) · [jdcalf.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jdcalf.c#L18) · [jdcalf.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jdcalf.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e5e07e6896ff9648"></a>
## `eraLd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bm` | `double` | [in] mass of the gravitating body (solar masses) |
| `p` | `double_array_3_parameter` | [in] direction from observer to source (unit vector) |
| `q` | `double_array_3_parameter` | [in] direction from body to source (unit vector) |
| `e` | `double_array_3_parameter` | [in] direction from body to observer (unit vector) |
| `em` | `double` | [in] distance from body to observer (au) |
| `dlim` | `double` | [in] deflection limiter |
| `p1` | `double_array_3_parameter` | [out] observer to deflected source (unit vector) |

```c
void eraLd ( double bm , double p [ 3 ] , double q [ 3 ] , double e [ 3 ] , double em , double dlim , double p1 [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLd`](../astro.lm2#L1266):**

```lm2
astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ld.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-4)

Source: [erfa.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154) · [ld.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L15) · [ld.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L20) · [ld.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L18) · [ld.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L19) · [ld.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L16) · [ld.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L23) · [ld.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_60fe4944af12c910"></a>
## `eraLdn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] number of bodies |
| `b` | `eraLDBODY_array` | [in] data for each of the n bodies: |
| `ob` | `double_array_3_parameter` | [in] barycentric position of the observer (au) |
| `sc` | `double_array_3_parameter` | [in] observer to star coord direction (unit vector) |
| `sn` | `double_array_3_parameter` | [out] observer to deflected star (unit vector) |

```c
void eraLdn ( int n , eraLDBODY b [ ] , double ob [ 3 ] , double sc [ 3 ] , double sn [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLdn`](../astro.lm2#L3702):**

```lm2
astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ldn.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-4)

Source: [erfa.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156) · [ldn.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L16) · [ldn.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L15) · [ldn.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L20) · [ldn.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L21) · [ldn.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_10be2e4f54b9597d"></a>
## `eraLdsun`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] direction from observer to star (unit vector) |
| `e` | `double_array_3_parameter` | [in] direction from Sun to observer (unit vector) |
| `em` | `double` | [in] distance from Sun to observer (au) |
| `p1` | `double_array_3_parameter` | [out] observer to deflected star (unit vector) |

```c
void eraLdsun ( double p [ 3 ] , double e [ 3 ] , double em , double p1 [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLdsun`](../astro.lm2#L1038):**

```lm2
astro\erfa\eraLdsun(input_p input_e input_em input_p1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ldsun.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-3)

Source: [erfa.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158) · [ldsun.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldsun.c#L13) · [ldsun.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldsun.c#L14) · [ldsun.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldsun.c#L12) · [ldsun.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldsun.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_07ff2b10d45d65c3"></a>
## `eraLteceq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `dl` | `double` | [in] ecliptic longitude (radians) |
| `db` | `double` | [in] ecliptic latitude (radians) |
| `dr` | `@double` | [out] ICRS right ascension (radians) |
| `dd` | `@double` | [out] ICRS declination (radians) |

```c
void eraLteceq ( double epj , double dl , double db , double * dr , double * dd )
```

**Native result:** `void`.

**Call shape [`eraLteceq`](../astro.lm2#L2809):**

```lm2
astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lteceq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-3)

Source: [erfa.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371) · [lteceq.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteceq.c#L14) · [lteceq.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteceq.c#L17) · [lteceq.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteceq.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b0646f3beb0ed6da"></a>
## `eraLtecm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rm` | `double_array_3_by_3_parameter` | [out] ICRS to ecliptic rotation matrix |

```c
void eraLtecm ( double epj , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtecm`](../astro.lm2#L1160):**

```lm2
astro\erfa\eraLtecm(input_epj input_rm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ltecm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-4)

Source: [erfa.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372) · [ltecm.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltecm.c#L13) · [ltecm.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltecm.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bc07d0569f2bfc6b"></a>
## `eraLteqec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `dr` | `double` | [in] ICRS right ascension (radians) |
| `dd` | `double` | [in] ICRS declination (radians) |
| `dl` | `@double` | [out] ecliptic longitude (radians) |
| `db` | `@double` | [out] ecliptic latitude (radians) |

```c
void eraLteqec ( double epj , double dr , double dd , double * dl , double * db )
```

**Native result:** `void`.

**Call shape [`eraLteqec`](../astro.lm2#L2825):**

```lm2
astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lteqec.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-3)

Source: [erfa.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373) · [lteqec.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteqec.c#L17) · [lteqec.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteqec.c#L14) · [lteqec.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteqec.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b7f2f61b98cebd22"></a>
## `eraLtp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix, J2000.0 to date |

```c
void eraLtp ( double epj , double rp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtp`](../astro.lm2#L1170):**

```lm2
astro\erfa\eraLtp(input_epj input_rp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ltp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-3)

Source: [erfa.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231) · [ltp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltp.c#L12) · [ltp.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltp.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e021044852681f3"></a>
## `eraLtpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rpb` | `double_array_3_by_3_parameter` | [out] precession+bias matrix, J2000.0 to date |

```c
void eraLtpb ( double epj , double rpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpb`](../astro.lm2#L1180):**

```lm2
astro\erfa\eraLtpb(input_epj input_rpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ltpb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-4)

Source: [erfa.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232) · [ltpb.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpb.c#L13) · [ltpb.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpb.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d686904272bfb00e"></a>
## `eraLtpecl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `vec` | `double_array_3_parameter` | [out] ecliptic pole unit vector |

```c
void eraLtpecl ( double epj , double vec [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpecl`](../astro.lm2#L1222):**

```lm2
astro\erfa\eraLtpecl(input_epj input_vec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ltpecl.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-4)

Source: [erfa.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233) · [ltpecl.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpecl.c#L13) · [ltpecl.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpecl.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c98496e6d1d2fc6d"></a>
## `eraLtpequ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `veq` | `double_array_3_parameter` | [out] equator pole unit vector |

```c
void eraLtpequ ( double epj , double veq [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpequ`](../astro.lm2#L1232):**

```lm2
astro\erfa\eraLtpequ(input_epj input_veq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ltpequ.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-4)

Source: [erfa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234) · [ltpequ.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpequ.c#L13) · [ltpequ.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpequ.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_efc8851b3578c9d6"></a>
## `eraMoon98`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TT date part A |
| `date2` | `double` | [in] TT date part B |
| `pv` | `double_array_2_by_3_parameter` | [out] Moon p,v, GCRS (au, au/d, Note 5) |

```c
void eraMoon98 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraMoon98`](../astro.lm2#L1279):**

```lm2
astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [moon98.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-5)

Source: [erfa.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175) · [moon98.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/moon98.c#L16) · [moon98.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/moon98.c#L17) · [moon98.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/moon98.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_04dbe3231e82a72c"></a>
## `eraNum00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `double_array_3_by_3_parameter` | [out] nutation matrix |

```c
void eraNum00a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum00a`](../astro.lm2#L1514):**

```lm2
astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [num00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-3)

Source: [erfa.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235) · [num00a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00a.c#L12) · [num00a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00a.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46e1a617821dc77c"></a>
## `eraNum00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `double_array_3_by_3_parameter` | [out] nutation matrix |

```c
void eraNum00b ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum00b`](../astro.lm2#L1521):**

```lm2
astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [num00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-3)

Source: [erfa.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236) · [num00b.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00b.c#L12) · [num00b.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00b.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7fb9df4aa33a644a"></a>
## `eraNum06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `double_array_3_by_3_parameter` | [out] nutation matrix |

```c
void eraNum06a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum06a`](../astro.lm2#L1528):**

```lm2
astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [num06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-3)

Source: [erfa.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237) · [num06a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num06a.c#L12) · [num06a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num06a.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f7e99c4c45207030"></a>
## `eraNumat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epsa` | `double` | [in] mean obliquity of date |
| `dpsi` | `double` | [in] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `double` | [in] nutation (argument 2 of the source group `dpsi, deps`). |
| `rmatn` | `double_array_3_by_3_parameter` | [out] nutation matrix |

```c
void eraNumat ( double epsa , double dpsi , double deps , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNumat`](../astro.lm2#L1693):**

```lm2
astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [numat.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-3)

Source: [erfa.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238) · [numat.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/numat.c#L13) · [numat.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/numat.c#L12) · [numat.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/numat.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_65927e5a5251823d"></a>
## `eraNut00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation, luni-solar + planetary (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation, luni-solar + planetary (argument 2 of the source group `dpsi, deps`). |

```c
void eraNut00a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Call shape [`eraNut00a`](../astro.lm2#L3047):**

```lm2
astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nut00a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-4)

Source: [erfa.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239) · [nut00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00a.c#L14) · [nut00a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00a.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_44ac6eb22c3f483c"></a>
## `eraNut00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation, luni-solar + planetary (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation, luni-solar + planetary (argument 2 of the source group `dpsi, deps`). |

```c
void eraNut00b ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Call shape [`eraNut00b`](../astro.lm2#L3055):**

```lm2
astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nut00b.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-4)

Source: [erfa.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240) · [nut00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00b.c#L13) · [nut00b.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00b.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_993933c37341d545"></a>
## `eraNut06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation, luni-solar + planetary (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation, luni-solar + planetary (argument 2 of the source group `dpsi, deps`). |

```c
void eraNut06a ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Call shape [`eraNut06a`](../astro.lm2#L3063):**

```lm2
astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nut06a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-4)

Source: [erfa.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241) · [nut06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut06a.c#L14) · [nut06a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut06a.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2c18d5b542494ebb"></a>
## `eraNut80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation in longitude (radians) |
| `deps` | `@double` | [out] nutation in obliquity (radians) |

```c
void eraNut80 ( double date1 , double date2 , double * dpsi , double * deps )
```

**Native result:** `void`.

**Call shape [`eraNut80`](../astro.lm2#L3071):**

```lm2
astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nut80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-4)

Source: [erfa.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242) · [nut80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut80.c#L13) · [nut80.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut80.c#L17) · [nut80.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut80.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bcd9d64dcb182e0b"></a>
## `eraNutm80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `rmatn` | `double_array_3_by_3_parameter` | [out] nutation matrix |

```c
void eraNutm80 ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNutm80`](../astro.lm2#L1535):**

```lm2
astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nutm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-3)

Source: [erfa.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243) · [nutm80.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nutm80.c#L12) · [nutm80.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nutm80.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cf96cef6d16df9e8"></a>
## `eraObl06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraObl06 ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraObl06`](../astro.lm2#L87):**

```lm2
astro\erfa\eraObl06(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [obl06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=en#line-4)

Source: [erfa.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244) · [obl06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/obl06.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d5faa0c84fc2ba63"></a>
## `eraObl80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraObl80 ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraObl80`](../astro.lm2#L93):**

```lm2
astro\erfa\eraObl80(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [obl80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=en#line-4)

Source: [erfa.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245) · [obl80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/obl80.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e73dd73718b7d56b"></a>
## `eraP06e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `eps0` | `@double` | [out] epsilon_0 |
| `psia` | `@double` | [out] psi_A |
| `oma` | `@double` | [out] omega_A |
| `bpa` | `@double` | [out] P_A |
| `bqa` | `@double` | [out] Q_A |
| `pia` | `@double` | [out] pi_A |
| `bpia` | `@double` | [out] Pi_A |
| `epsa` | `@double` | [out] obliquity epsilon_A |
| `chia` | `@double` | [out] chi_A |
| `za` | `@double` | [out] z_A |
| `zetaa` | `@double` | [out] zeta_A |
| `thetaa` | `@double` | [out] theta_A |
| `pa` | `@double` | [out] p_A |
| `gam` | `@double` | [out] F-W angle gamma_J2000 |
| `phi` | `@double` | [out] F-W angle phi_J2000 |
| `psi` | `@double` | [out] F-W angle psi_J2000 |

```c
void eraP06e ( double date1 , double date2 , double * eps0 , double * psia , double * oma , double * bpa , double * bqa , double * pia , double * bpia , double * epsa , double * chia , double * za , double * zetaa , double * thetaa , double * pa , double * gam , double * phi , double * psi )
```

**Native result:** `void`.

**Call shape [`eraP06e`](../astro.lm2#L3416):**

```lm2
astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [p06e.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-4)

Source: [erfa.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246) · [p06e.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L24) · [p06e.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L27) · [p06e.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L25) · [p06e.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L29) · [p06e.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L18) · [p06e.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L21) · [p06e.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L28) · [p06e.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L34) · [p06e.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L23) · [p06e.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L33) · [p06e.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L35) · [p06e.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L26) · [p06e.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L36) · [p06e.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L22) · [p06e.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L32) · [p06e.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L30) · [p06e.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_03f0bbbee1018129"></a>
## `eraP2pv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector |
| `pv` | `double_array_2_by_3_parameter` | [out] pv-vector |

```c
void eraP2pv ( double p [ 3 ] , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraP2pv`](../astro.lm2#L994):**

```lm2
astro\erfa\eraP2pv(input_p input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [p2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-3)

Source: [erfa.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461) · [p2pv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2pv.c#L12) · [p2pv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2pv.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fddd09db243795cd"></a>
## `eraP2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector |
| `theta` | `@double` | [out] longitude angle (radians) |
| `phi` | `@double` | [out] latitude angle (radians) |
| `r` | `@double` | [out] radial distance |

```c
void eraP2s ( double p [ 3 ] , double * theta , double * phi , double * r )
```

**Native result:** `void`.

**Call shape [`eraP2s`](../astro.lm2#L1111):**

```lm2
astro\erfa\eraP2s(input_p input_theta input_phi input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [p2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-3)

Source: [erfa.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492) · [p2s.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2s.c#L12) · [p2s.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2s.c#L16) · [p2s.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2s.c#L17) · [p2s.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2s.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a0caf67b36370b1e"></a>
## `eraPap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] direction of reference point |
| `b` | `double_array_3_parameter` | [in] direction of point whose PA is required |

**LMX result type:** `double`.

```c
double eraPap ( double a [ 3 ] , double b [ 3 ] )
```

VectorMatrix/SeparationAndAngle

**Native result:** `double`.

**Call shape [`eraPap`](../astro.lm2#L500):**

```lm2
astro\erfa\eraPap(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pap.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=en#line-3)

Source: [erfa.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L484) · [erfa.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485) · [pap.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pap.c#L12) · [pap.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pap.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_55eb6951dec08043"></a>
## `eraPas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `al` | `double` | [in] longitude of point A (e.g. RA) in radians |
| `ap` | `double` | [in] latitude of point A (e.g. Dec) in radians |
| `bl` | `double` | [in] longitude of point B |
| `bp` | `double` | [in] latitude of point B |

**LMX result type:** `double`.

```c
double eraPas ( double al , double ap , double bl , double bp )
```

**Native result:** `double`.

**Call shape [`eraPas`](../astro.lm2#L32):**

```lm2
astro\erfa\eraPas(input_al input_ap input_bl input_bp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pas.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-3)

Source: [erfa.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486) · [pas.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pas.c#L12) · [pas.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pas.c#L13) · [pas.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pas.c#L14) · [pas.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pas.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0617d01ad64e9ba2"></a>
## `eraPb06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `bzeta` | `@double` | [out] 1st rotation: radians cw around z |
| `bz` | `@double` | [out] 3rd rotation: radians cw around z |
| `btheta` | `@double` | [out] 2nd rotation: radians ccw around y |

```c
void eraPb06 ( double date1 , double date2 , double * bzeta , double * bz , double * btheta )
```

**Native result:** `void`.

**Call shape [`eraPb06`](../astro.lm2#L3265):**

```lm2
astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-3)

Source: [erfa.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252) · [pb06.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pb06.c#L20) · [pb06.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pb06.c#L19) · [pb06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pb06.c#L18) · [pb06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pb06.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46012da0a9b23792"></a>
## `eraPdp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector |
| `b` | `double_array_3_parameter` | [in] second p-vector |

**LMX result type:** `double`.

```c
double eraPdp ( double a [ 3 ] , double b [ 3 ] )
```

VectorMatrix/VectorOps

**Native result:** `double`.

**Call shape [`eraPdp`](../astro.lm2#L507):**

```lm2
astro\erfa\eraPdp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=en#line-3)

Source: [erfa.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L502) · [erfa.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503) · [pdp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pdp.c#L12) · [pdp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pdp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a9fed392bd892dfa"></a>
## `eraPfw06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `gamb` | `@double` | [out] F-W angle gamma_bar (radians) |
| `phib` | `@double` | [out] F-W angle phi_bar (radians) |
| `psib` | `@double` | [out] F-W angle psi_bar (radians) |
| `epsa` | `@double` | [out] F-W angle epsilon_A (radians) |

```c
void eraPfw06 ( double date1 , double date2 , double * gamb , double * phib , double * psib , double * epsa )
```

**Native result:** `void`.

**Call shape [`eraPfw06`](../astro.lm2#L3373):**

```lm2
astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pfw06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-4)

Source: [erfa.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254) · [pfw06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L14) · [pfw06.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L20) · [pfw06.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L17) · [pfw06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L18) · [pfw06.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2e4a79ca59c0ab83"></a>
## `eraPlan94`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date part A |
| `date2` | `double` | [in] TDB date part B |
| `np` | `int` | [in] planet (1=Mercury, 2=Venus, 3=EMB, 4=Mars, 5=Jupiter, 6=Saturn, 7=Uranus, 8=Neptune) |
| `pv` | `double_array_2_by_3_parameter` | [out] planet p,v (heliocentric, J2000.0, au,au/d) |

**LMX result type:** `int`.

```c
int eraPlan94 ( double date1 , double date2 , int np , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraPlan94`](../astro.lm2#L3032):**

```lm2
astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [plan94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-4)

Source: [erfa.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176) · [plan94.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/plan94.c#L17) · [plan94.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/plan94.c#L18) · [plan94.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/plan94.c#L19) · [plan94.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/plan94.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1211587f2ddd1f98"></a>
## `eraPm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector |

**LMX result type:** `double`.

```c
double eraPm ( double p [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraPm`](../astro.lm2#L522):**

```lm2
astro\erfa\eraPm(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=en#line-3)

Source: [erfa.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504) · [pm.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pm.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_725fd345760f7b12"></a>
## `eraPmat00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |

```c
void eraPmat00 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat00`](../astro.lm2#L1438):**

```lm2
astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmat00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-3)

Source: [erfa.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256) · [pmat00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat00.c#L13) · [pmat00.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat00.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e13128b09ebee9e1"></a>
## `eraPmat06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |

```c
void eraPmat06 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat06`](../astro.lm2#L1445):**

```lm2
astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmat06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-3)

Source: [erfa.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257) · [pmat06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat06.c#L13) · [pmat06.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat06.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_431601e72cc80bd3"></a>
## `eraPmat76`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] ending date, TT (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] ending date, TT (argument 2 of the source group `date1, date2`). |
| `rmatp` | `double_array_3_by_3_parameter` | [out] precession matrix, J2000.0 -> date1+date2 |

```c
void eraPmat76 ( double date1 , double date2 , double rmatp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat76`](../astro.lm2#L1547):**

```lm2
astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmat76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-4)

Source: [erfa.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258) · [pmat76.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat76.c#L13) · [pmat76.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat76.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_89c0a274ef433bf9"></a>
## `eraPmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector |
| `b` | `double_array_3_parameter` | [in] second p-vector |
| `amb` | `double_array_3_parameter` | [out] a - b |

```c
void eraPmp ( double a [ 3 ] , double b [ 3 ] , double amb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmp`](../astro.lm2#L464):**

```lm2
astro\erfa\eraPmp(input_a input_b input_amb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-3)

Source: [erfa.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505) · [pmp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmp.c#L12) · [pmp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmp.c#L16) · [pmp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9146216701150a2b"></a>
## `eraPmpx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `double` | [in] ICRS RA at catalog epoch (radians) |
| `dc` | `double` | [in] ICRS Dec at catalog epoch (radians) |
| `pr` | `double` | [in] RA proper motion (radians/year, Note 1) |
| `pd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcsec) |
| `rv` | `double` | [in] radial velocity (km/s, +ve if receding) |
| `pmt` | `double` | [in] proper motion time interval (SSB, Julian years) |
| `pob` | `double_array_3_parameter` | [in] SSB to observer vector (au) |
| `pco` | `double_array_3_parameter` | [out] coordinate direction (BCRS unit vector) |

```c
void eraPmpx ( double rc , double dc , double pr , double pd , double px , double rv , double pmt , double pob [ 3 ] , double pco [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmpx`](../astro.lm2#L1939):**

```lm2
astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmpx.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-4)

Source: [erfa.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159) · [pmpx.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L15) · [pmpx.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L24) · [pmpx.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L17) · [pmpx.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L20) · [pmpx.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L21) · [pmpx.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L16) · [pmpx.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L18) · [pmpx.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a03069dffbf7f552"></a>
## `eraPmsafe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ra1` | `double` | [in] right ascension (radians), before |
| `dec1` | `double` | [in] declination (radians), before |
| `pmr1` | `double` | [in] RA proper motion (radians/year), before |
| `pmd1` | `double` | [in] Dec proper motion (radians/year), before |
| `px1` | `double` | [in] parallax (arcseconds), before |
| `rv1` | `double` | [in] radial velocity (km/s, +ve = receding), before |
| `ep1a` | `double` | [in] "before" epoch, part A |
| `ep1b` | `double` | [in] "before" epoch, part B |
| `ep2a` | `double` | [in] "after" epoch, part A |
| `ep2b` | `double` | [in] "after" epoch, part B |
| `ra2` | `@double` | [out] right ascension (radians), after |
| `dec2` | `@double` | [out] declination (radians), after |
| `pmr2` | `@double` | [out] RA proper motion (radians/year), after |
| `pmd2` | `@double` | [out] Dec proper motion (radians/year), after |
| `px2` | `@double` | [out] parallax (arcseconds), after |
| `rv2` | `@double` | [out] radial velocity (km/s, +ve = receding), after |

**LMX result type:** `int`.

```c
int eraPmsafe ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Native result:** `int`.

**Call shape [`eraPmsafe`](../astro.lm2#L2028):**

```lm2
astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pmsafe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-3)

Source: [erfa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162) · [pmsafe.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L18) · [pmsafe.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L30) · [pmsafe.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L23) · [pmsafe.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L24) · [pmsafe.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L25) · [pmsafe.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L26) · [pmsafe.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L20) · [pmsafe.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L32) · [pmsafe.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L19) · [pmsafe.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L31) · [pmsafe.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L21) · [pmsafe.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L33) · [pmsafe.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L17) · [pmsafe.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L29) · [pmsafe.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L22) · [pmsafe.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_58a213635e1f3c33"></a>
## `eraPn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [in] p-vector |
| `r` | `@double` | [out] modulus |
| `u` | `double_array_3_parameter` | [out] unit vector |

```c
void eraPn ( double p [ 3 ] , double * r , double u [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn`](../astro.lm2#L1082):**

```lm2
astro\erfa\eraPn(input_p input_r input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-3)

Source: [erfa.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506) · [pn.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn.c#L12) · [pn.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn.c#L15) · [pn.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_31173781bb289bc3"></a>
## `eraPn00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `double` | [in] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `double` | [in] nutation (argument 2 of the source group `dpsi, deps`). |
| `epsa` | `@double` | [out] mean obliquity |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |
| `rn` | `double_array_3_by_3_parameter` | [out] nutation matrix |
| `rbpn` | `double_array_3_by_3_parameter` | [out] GCRS-to-true matrix |

```c
void eraPn00 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00`](../astro.lm2#L2538):**

```lm2
astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-3)

Source: [erfa.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259) · [pn00.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L17) · [pn00.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L18) · [pn00.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L21) · [pn00.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L22) · [pn00.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L24) · [pn00.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L26) · [pn00.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L25) · [pn00.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_dd5b54774aeb471d"></a>
## `eraPn00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation (argument 2 of the source group `dpsi, deps`). |
| `epsa` | `@double` | [out] mean obliquity |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |
| `rn` | `double_array_3_by_3_parameter` | [out] nutation matrix |
| `rbpn` | `double_array_3_by_3_parameter` | [out] GCRS-to-true matrix |

```c
void eraPn00a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00a`](../astro.lm2#L3326):**

```lm2
astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-3)

Source: [erfa.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263) · [pn00a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L17) · [pn00a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L20) · [pn00a.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L21) · [pn00a.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L22) · [pn00a.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L24) · [pn00a.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L26) · [pn00a.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L25) · [pn00a.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bbfb71eb1e1cf729"></a>
## `eraPn00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation (argument 2 of the source group `dpsi, deps`). |
| `epsa` | `@double` | [out] mean obliquity |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |
| `rn` | `double_array_3_by_3_parameter` | [out] nutation matrix |
| `rbpn` | `double_array_3_by_3_parameter` | [out] GCRS-to-true matrix |

```c
void eraPn00b ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00b`](../astro.lm2#L3340):**

```lm2
astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-3)

Source: [erfa.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267) · [pn00b.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L17) · [pn00b.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L20) · [pn00b.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L21) · [pn00b.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L22) · [pn00b.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L24) · [pn00b.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L26) · [pn00b.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L25) · [pn00b.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2b0c4287886e31d5"></a>
## `eraPn06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `double` | [in] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `double` | [in] nutation (argument 2 of the source group `dpsi, deps`). |
| `epsa` | `@double` | [out] mean obliquity |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |
| `rn` | `double_array_3_by_3_parameter` | [out] nutation matrix |
| `rbpn` | `double_array_3_by_3_parameter` | [out] GCRS-to-true matrix |

```c
void eraPn06 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn06`](../astro.lm2#L2552):**

```lm2
astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-4)

Source: [erfa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271) · [pn06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L18) · [pn06.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L19) · [pn06.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L22) · [pn06.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L23) · [pn06.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L25) · [pn06.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L27) · [pn06.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L26) · [pn06.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f31af7d836933260"></a>
## `eraPn06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsi` | `@double` | [out] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `@double` | [out] nutation (argument 2 of the source group `dpsi, deps`). |
| `epsa` | `@double` | [out] mean obliquity |
| `rb` | `double_array_3_by_3_parameter` | [out] frame bias matrix |
| `rp` | `double_array_3_by_3_parameter` | [out] precession matrix |
| `rbp` | `double_array_3_by_3_parameter` | [out] bias-precession matrix |
| `rn` | `double_array_3_by_3_parameter` | [out] nutation matrix |
| `rbpn` | `double_array_3_by_3_parameter` | [out] GCRS-to-true matrix |

```c
void eraPn06a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn06a`](../astro.lm2#L3354):**

```lm2
astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pn06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-3)

Source: [erfa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275) · [pn06a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L17) · [pn06a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L20) · [pn06a.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L21) · [pn06a.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L22) · [pn06a.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L24) · [pn06a.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L26) · [pn06a.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L25) · [pn06a.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3a564a5b0ac52a3a"></a>
## `eraPnm00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `double_array_3_by_3_parameter` | [out] bias-precession-nutation matrix |

```c
void eraPnm00a ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm00a`](../astro.lm2#L1457):**

```lm2
astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pnm00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-3)

Source: [erfa.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279) · [pnm00a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00a.c#L13) · [pnm00a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00a.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c3b1c88c57b0326e"></a>
## `eraPnm00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `double_array_3_by_3_parameter` | [out] bias-precession-nutation matrix |

```c
void eraPnm00b ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm00b`](../astro.lm2#L1464):**

```lm2
astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pnm00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-3)

Source: [erfa.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280) · [pnm00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00b.c#L13) · [pnm00b.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00b.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_467676fb91f33166"></a>
## `eraPnm06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rnpb` | `double_array_3_by_3_parameter` | [out] bias-precession-nutation matrix |

```c
void eraPnm06a ( double date1 , double date2 , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm06a`](../astro.lm2#L1571):**

```lm2
astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pnm06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-3)

Source: [erfa.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281) · [pnm06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm06a.c#L14) · [pnm06a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm06a.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bb18df9a705af6c8"></a>
## `eraPnm80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatpn` | `double_array_3_by_3_parameter` | [out] combined precession/nutation matrix |

```c
void eraPnm80 ( double date1 , double date2 , double rmatpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm80`](../astro.lm2#L1559):**

```lm2
astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pnm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-3)

Source: [erfa.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282) · [pnm80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm80.c#L13) · [pnm80.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm80.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_630ad5a4c70b413d"></a>
## `eraPom00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xp` | `double` | [in] coordinates of the pole (radians, Note 1) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 1) (argument 2 of the source group `xp, yp`). |
| `sp` | `double` | [in] the TIO locator s' (radians, Note 2) |
| `rpom` | `double_array_3_by_3_parameter` | [out] polar-motion matrix |

```c
void eraPom00 ( double xp , double yp , double sp , double rpom [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPom00`](../astro.lm2#L1721):**

```lm2
astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pom00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-3)

Source: [erfa.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283) · [pom00.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pom00.c#L16) · [pom00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pom00.c#L13) · [pom00.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pom00.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5aea49dd05f0f6a2"></a>
## `eraPpp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector |
| `b` | `double_array_3_parameter` | [in] second p-vector |
| `apb` | `double_array_3_parameter` | [out] a + b |

```c
void eraPpp ( double a [ 3 ] , double b [ 3 ] , double apb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPpp`](../astro.lm2#L476):**

```lm2
astro\erfa\eraPpp(input_a input_b input_apb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ppp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-3)

Source: [erfa.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507) · [ppp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppp.c#L12) · [ppp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppp.c#L16) · [ppp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14a5de8fcc65b38e"></a>
## `eraPpsp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector |
| `s` | `double` | [in] scalar (multiplier for b) |
| `b` | `double_array_3_parameter` | [in] second p-vector |
| `apsb` | `double_array_3_parameter` | [out] a + s*b |

```c
void eraPpsp ( double a [ 3 ] , double s , double b [ 3 ] , double apsb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPpsp`](../astro.lm2#L1069):**

```lm2
astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ppsp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-3)

Source: [erfa.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508) · [ppsp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppsp.c#L12) · [ppsp.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppsp.c#L17) · [ppsp.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppsp.c#L14) · [ppsp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppsp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b711333f615992c4"></a>
## `eraPr00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `dpsipr` | `@double` | [out] precession corrections (argument 1 of the source group `dpsipr, depspr`). |
| `depspr` | `@double` | [out] precession corrections (argument 2 of the source group `dpsipr, depspr`). |

```c
void eraPr00 ( double date1 , double date2 , double * dpsipr , double * depspr )
```

**Native result:** `void`.

**Call shape [`eraPr00`](../astro.lm2#L3085):**

```lm2
astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pr00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-4)

Source: [erfa.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284) · [pr00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pr00.c#L14) · [pr00.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pr00.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_53ae70c91e9d5979"></a>
## `eraPrec76`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date01` | `double` | [in] TDB starting date (argument 1 of the source group `date01, date02`). |
| `date02` | `double` | [in] TDB starting date (argument 2 of the source group `date01, date02`). |
| `date11` | `double` | [in] TDB ending date (argument 1 of the source group `date11, date12`). |
| `date12` | `double` | [in] TDB ending date (argument 2 of the source group `date11, date12`). |
| `zeta` | `@double` | [out] 1st rotation: radians cw around z |
| `z` | `@double` | [out] 3rd rotation: radians cw around z |
| `theta` | `@double` | [out] 2nd rotation: radians ccw around y |

```c
void eraPrec76 ( double date01 , double date02 , double date11 , double date12 , double * zeta , double * z , double * theta )
```

**Native result:** `void`.

**Call shape [`eraPrec76`](../astro.lm2#L2704):**

```lm2
astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [prec76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-4)

Source: [erfa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286) · [prec76.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L18) · [prec76.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L19) · [prec76.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L24) · [prec76.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L23) · [prec76.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ccea65c4d349e75f"></a>
## `eraPv2p`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `p` | `double_array_3_parameter` | [out] p-vector |

```c
void eraPv2p ( double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPv2p`](../astro.lm2#L800):**

```lm2
astro\erfa\eraPv2p(input_pv input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pv2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-3)

Source: [erfa.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462) · [pv2p.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2p.c#L15) · [pv2p.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2p.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_72c52fa57a85e345"></a>
## `eraPv2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `theta` | `@double` | [out] longitude angle (radians) |
| `phi` | `@double` | [out] latitude angle (radians) |
| `r` | `@double` | [out] radial distance |
| `td` | `@double` | [out] rate of change of theta |
| `pd` | `@double` | [out] rate of change of phi |
| `rd` | `@double` | [out] rate of change of r |

```c
void eraPv2s ( double pv [ 2 ] [ 3 ] , double * theta , double * phi , double * r , double * td , double * pd , double * rd )
```

**Native result:** `void`.

**Call shape [`eraPv2s`](../astro.lm2#L856):**

```lm2
astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pv2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-3)

Source: [erfa.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493) · [pv2s.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L21) · [pv2s.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L18) · [pv2s.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L14) · [pv2s.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L19) · [pv2s.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L22) · [pv2s.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L20) · [pv2s.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_924e83b3e06c27a0"></a>
## `eraPvdpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_2_by_3_parameter` | [in] first pv-vector |
| `b` | `double_array_2_by_3_parameter` | [in] second pv-vector |
| `adb` | `double_array_2_parameter` | [out] a . b (see note) |

```c
void eraPvdpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double adb [ 2 ] )
```

**Native result:** `void`.

**Call shape [`eraPvdpv`](../astro.lm2#L789):**

```lm2
astro\erfa\eraPvdpv(input_a input_b input_adb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvdpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-3)

Source: [erfa.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509) · [pvdpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvdpv.c#L12) · [pvdpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvdpv.c#L16) · [pvdpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvdpv.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f30f3d104f504308"></a>
## `eraPvm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `r` | `@double` | [out] modulus of position component |
| `s` | `@double` | [out] modulus of velocity component |

```c
void eraPvm ( double pv [ 2 ] [ 3 ] , double * r , double * s )
```

**Native result:** `void`.

**Call shape [`eraPvm`](../astro.lm2#L813):**

```lm2
astro\erfa\eraPvm(input_pv input_r input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-3)

Source: [erfa.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510) · [pvm.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvm.c#L12) · [pvm.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvm.c#L15) · [pvm.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvm.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1650c429e91e1fce"></a>
## `eraPvmpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_2_by_3_parameter` | [in] first pv-vector |
| `b` | `double_array_2_by_3_parameter` | [in] second pv-vector |
| `amb` | `double_array_2_by_3_parameter` | [out] a - b |

```c
void eraPvmpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double amb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvmpv`](../astro.lm2#L361):**

```lm2
astro\erfa\eraPvmpv(input_a input_b input_amb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvmpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-3)

Source: [erfa.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511) · [pvmpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvmpv.c#L12) · [pvmpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvmpv.c#L16) · [pvmpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvmpv.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fc091eb467fb53e6"></a>
## `eraPvppv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_2_by_3_parameter` | [in] first pv-vector |
| `b` | `double_array_2_by_3_parameter` | [in] second pv-vector |
| `apb` | `double_array_2_by_3_parameter` | [out] a + b |

```c
void eraPvppv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double apb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvppv`](../astro.lm2#L373):**

```lm2
astro\erfa\eraPvppv(input_a input_b input_apb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvppv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-3)

Source: [erfa.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512) · [pvppv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvppv.c#L12) · [pvppv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvppv.c#L16) · [pvppv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvppv.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_247e308844c15175"></a>
## `eraPvstar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector (au, au/day) |
| `ra` | `@double` | [out] right ascension (radians) |
| `dec` | `@double` | [out] declination (radians) |
| `pmr` | `@double` | [out] RA proper motion (radians/year) |
| `pmd` | `@double` | [out] Dec proper motion (radians/year) |
| `px` | `@double` | [out] parallax (arcsec) |
| `rv` | `@double` | [out] radial velocity (km/s, positive = receding) |

**LMX result type:** `int`.

```c
int eraPvstar ( double pv [ 2 ] [ 3 ] , double * ra , double * dec , double * pmr , double * pmd , double * px , double * rv )
```

Astronomy/SpaceMotion

**Native result:** `int`.

**Call shape [`eraPvstar`](../astro.lm2#L836):**

```lm2
astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvstar.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-4)

Source: [erfa.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L321) · [erfa.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322) · [pvstar.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L18) · [pvstar.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L20) · [pvstar.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L19) · [pvstar.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L14) · [pvstar.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L21) · [pvstar.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L17) · [pvstar.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvstar.c#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6f80fdd849af0442"></a>
## `eraPvtob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `elong` | `double` | [in] longitude (radians, east +ve, Note 1) |
| `phi` | `double` | [in] latitude (geodetic, radians, Note 1) |
| `height` | `double` | [in] height above ref. ellipsoid (geodetic, m) |
| `xp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 2) (argument 2 of the source group `xp, yp`). |
| `sp` | `double` | [in] the TIO locator s' (radians, Note 2) |
| `theta` | `double` | [in] Earth rotation angle (radians, Note 3) |
| `pv` | `double_array_2_by_3_parameter` | [out] position/velocity vector (m, m/s, CIRS) |

```c
void eraPvtob ( double elong , double phi , double height , double xp , double yp , double sp , double theta , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvtob`](../astro.lm2#L1914):**

```lm2
astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvtob.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-4)

Source: [erfa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167) · [pvtob.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L15) · [pvtob.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L17) · [pvtob.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L16) · [pvtob.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L23) · [pvtob.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L19) · [pvtob.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L20) · [pvtob.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6255a08c7a492a19"></a>
## `eraPvu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `double` | [in] time interval |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `upv` | `double_array_2_by_3_parameter` | [out] p updated, v unchanged |

```c
void eraPvu ( double dt , double pv [ 2 ] [ 3 ] , double upv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvu`](../astro.lm2#L1124):**

```lm2
astro\erfa\eraPvu(input_dt input_pv input_upv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvu.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-3)

Source: [erfa.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513) · [pvu.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvu.c#L12) · [pvu.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvu.c#L13) · [pvu.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvu.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_173cbac2f675ecbe"></a>
## `eraPvup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `double` | [in] time interval |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `p` | `double_array_3_parameter` | [out] p-vector |

```c
void eraPvup ( double dt , double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvup`](../astro.lm2#L1149):**

```lm2
astro\erfa\eraPvup(input_dt input_pv input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvup.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-3)

Source: [erfa.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514) · [pvup.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvup.c#L12) · [pvup.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvup.c#L16) · [pvup.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvup.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_62a289c32c42fc7f"></a>
## `eraPvxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_2_by_3_parameter` | [in] first pv-vector |
| `b` | `double_array_2_by_3_parameter` | [in] second pv-vector |
| `axb` | `double_array_2_by_3_parameter` | [out] a x b |

```c
void eraPvxpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double axb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvxpv`](../astro.lm2#L385):**

```lm2
astro\erfa\eraPvxpv(input_a input_b input_axb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pvxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-3)

Source: [erfa.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515) · [pvxpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvxpv.c#L12) · [pvxpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvxpv.c#L16) · [pvxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvxpv.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_914b5519b824f9c3"></a>
## `eraPxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector |
| `b` | `double_array_3_parameter` | [in] second p-vector |
| `axb` | `double_array_3_parameter` | [out] a x b |

```c
void eraPxp ( double a [ 3 ] , double b [ 3 ] , double axb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPxp`](../astro.lm2#L488):**

```lm2
astro\erfa\eraPxp(input_a input_b input_axb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-3)

Source: [erfa.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516) · [pxp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pxp.c#L12) · [pxp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pxp.c#L16) · [pxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pxp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b00c1b2a57321d9b"></a>
## `eraRefco`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `phpa` | `double` | [in] pressure at the observer (hPa = millibar) |
| `tc` | `double` | [in] ambient temperature at the observer (deg C) |
| `rh` | `double` | [in] relative humidity at the observer (range 0-1) |
| `wl` | `double` | [in] wavelength (micrometers) |
| `refa` | `@double` | [out] tan Z coefficient (radians) |
| `refb` | `@double` | [out] tan^3 Z coefficient (radians) |

```c
void eraRefco ( double phpa , double tc , double rh , double wl , double * refa , double * refb )
```

**Native result:** `void`.

**Call shape [`eraRefco`](../astro.lm2#L2647):**

```lm2
astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [refco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-4)

Source: [erfa.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169) · [refco.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L19) · [refco.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L25) · [refco.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L26) · [refco.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L21) · [refco.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L20) · [refco.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0003c13aa1446c24"></a>
## `eraRm2v`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] rotation matrix |
| `w` | `double_array_3_parameter` | [out] rotation vector |

```c
void eraRm2v ( double r [ 3 ] [ 3 ] , double w [ 3 ] )
```

VectorMatrix/RotationVectors

**Native result:** `void`.

**Call shape [`eraRm2v`](../astro.lm2#L915):**

```lm2
astro\erfa\eraRm2v(input_r input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rm2v.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=en#line-3)

Source: [erfa.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L480) · [erfa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481) · [rm2v.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rm2v.c#L12) · [rm2v.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rm2v.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1aad26e2bf9fe3b5"></a>
## `eraRv2m`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `double_array_3_parameter` | [in] rotation vector |
| `r` | `double_array_3_by_3_parameter` | [out] rotation matrix |

```c
void eraRv2m ( double w [ 3 ] , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRv2m`](../astro.lm2#L1005):**

```lm2
astro\erfa\eraRv2m(input_w input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rv2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-3)

Source: [erfa.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482) · [rv2m.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rv2m.c#L15) · [rv2m.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rv2m.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffafccf0aa489ca5"></a>
## `eraRx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `phi` | `double` | [in] angle (radians) |
| `r` | `double_array_3_by_3_parameter` | [in,out] r-matrix, rotated |

```c
void eraRx ( double phi , double r [ 3 ] [ 3 ] )
```

VectorMatrix/BuildRotations

**Native result:** `void`.

**Call shape [`eraRx`](../astro.lm2#L1191):**

```lm2
astro\erfa\eraRx(input_phi input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=en#line-3)

Source: [erfa.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L452) · [erfa.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453) · [rx.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rx.c#L12) · [rx.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rx.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_13a0b2a5781299af"></a>
## `eraRxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix |
| `p` | `double_array_3_parameter` | [in] p-vector |
| `rp` | `double_array_3_parameter` | [out] r * p |

```c
void eraRxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double rp [ 3 ] )
```

VectorMatrix/MatrixVectorProducts

**Native result:** `void`.

**Call shape [`eraRxp`](../astro.lm2#L929):**

```lm2
astro\erfa\eraRxp(input_r input_p input_rp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-3)

Source: [erfa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L474) · [erfa.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475) · [rxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxp.c#L13) · [rxp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxp.c#L12) · [rxp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxp.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d4b1dfb196dac001"></a>
## `eraRxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `rpv` | `double_array_2_by_3_parameter` | [out] r * pv |

```c
void eraRxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double rpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRxpv`](../astro.lm2#L881):**

```lm2
astro\erfa\eraRxpv(input_r input_pv input_rpv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-3)

Source: [erfa.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476) · [rxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxpv.c#L13) · [rxpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxpv.c#L12) · [rxpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxpv.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9d724135dc16fb82"></a>
## `eraRxr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_by_3_parameter` | [in] first r-matrix |
| `b` | `double_array_3_by_3_parameter` | [in] second r-matrix |
| `atb` | `double_array_3_by_3_parameter` | [out] a * b |

```c
void eraRxr ( double a [ 3 ] [ 3 ] , double b [ 3 ] [ 3 ] , double atb [ 3 ] [ 3 ] )
```

VectorMatrix/MatrixOps

**Native result:** `void`.

**Call shape [`eraRxr`](../astro.lm2#L417):**

```lm2
astro\erfa\eraRxr(input_a input_b input_atb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rxr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-3)

Source: [erfa.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L470) · [erfa.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471) · [rxr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxr.c#L12) · [rxr.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxr.c#L16) · [rxr.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxr.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2878fa4197ef9687"></a>
## `eraRy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] angle (radians) |
| `r` | `double_array_3_by_3_parameter` | [in,out] r-matrix, rotated |

```c
void eraRy ( double theta , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRy`](../astro.lm2#L1211):**

```lm2
astro\erfa\eraRy(input_theta input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ry.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-3)

Source: [erfa.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454) · [ry.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ry.c#L15) · [ry.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ry.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7af55ce6e6145a79"></a>
## `eraRz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psi` | `double` | [in] angle (radians) |
| `r` | `double_array_3_by_3_parameter` | [in,out] r-matrix, rotated |

```c
void eraRz ( double psi , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRz`](../astro.lm2#L1201):**

```lm2
astro\erfa\eraRz(input_psi input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-3)

Source: [erfa.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455) · [rz.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rz.c#L12) · [rz.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rz.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_621d64311cdf694a"></a>
## `eraS00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `double` | [in] CIP coordinates (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] CIP coordinates (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double eraS00 ( double date1 , double date2 , double x , double y )
```

**Native result:** `double`.

**Call shape [`eraS00`](../astro.lm2#L167):**

```lm2
astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-4)

Source: [erfa.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289) · [s00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00.c#L15) · [s00.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0afe551e5626306b"></a>
## `eraS00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraS00a ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraS00a`](../astro.lm2#L99):**

```lm2
astro\erfa\eraS00a(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=en#line-3)

Source: [erfa.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290) · [s00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00a.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3ff6f16c46bab0df"></a>
## `eraS00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraS00b ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraS00b`](../astro.lm2#L105):**

```lm2
astro\erfa\eraS00b(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=en#line-3)

Source: [erfa.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291) · [s00b.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00b.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7dfbcb94d5e76607"></a>
## `eraS06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `double` | [in] CIP coordinates (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] CIP coordinates (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double eraS06 ( double date1 , double date2 , double x , double y )
```

**Native result:** `double`.

**Call shape [`eraS06`](../astro.lm2#L175):**

```lm2
astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-4)

Source: [erfa.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292) · [s06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s06.c#L15) · [s06.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s06.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0ca2aeb745da2c50"></a>
## `eraS06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraS06a ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraS06a`](../astro.lm2#L111):**

```lm2
astro\erfa\eraS06a(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=en#line-3)

Source: [erfa.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293) · [s06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s06a.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_00e949a4d10d7562"></a>
## `eraS2c`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] longitude angle (radians) |
| `phi` | `double` | [in] latitude angle (radians) |
| `c` | `double_array_3_parameter` | [out] direction cosines |

```c
void eraS2c ( double theta , double phi , double c [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2c`](../astro.lm2#L1625):**

```lm2
astro\erfa\eraS2c(input_theta input_phi input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s2c.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-3)

Source: [erfa.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496) · [s2c.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2c.c#L16) · [s2c.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2c.c#L13) · [s2c.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2c.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3c83e5d66dd6caa0"></a>
## `eraS2p`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] longitude angle (radians) |
| `phi` | `double` | [in] latitude angle (radians) |
| `r` | `double` | [in] radial distance |
| `p` | `double_array_3_parameter` | [out] Cartesian coordinates |

```c
void eraS2p ( double theta , double phi , double r , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2p`](../astro.lm2#L1736):**

```lm2
astro\erfa\eraS2p(input_theta input_phi input_r input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-3)

Source: [erfa.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497) · [s2p.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2p.c#L17) · [s2p.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2p.c#L13) · [s2p.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2p.c#L14) · [s2p.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2p.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b60d234589f2793a"></a>
## `eraS2pv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] longitude angle (radians) |
| `phi` | `double` | [in] latitude angle (radians) |
| `r` | `double` | [in] radial distance |
| `td` | `double` | [in] rate of change of theta |
| `pd` | `double` | [in] rate of change of phi |
| `rd` | `double` | [in] rate of change of r |
| `pv` | `double_array_2_by_3_parameter` | [out] pv-vector |

```c
void eraS2pv ( double theta , double phi , double r , double td , double pd , double rd , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2pv`](../astro.lm2#L1848):**

```lm2
astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-3)

Source: [erfa.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498) · [s2pv.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L18) · [s2pv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L15) · [s2pv.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L22) · [s2pv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L16) · [s2pv.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L19) · [s2pv.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L17) · [s2pv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_42e45fe6f38ba8f1"></a>
## `eraS2xpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `double` | [in] scalar to multiply position component by |
| `s2` | `double` | [in] scalar to multiply velocity component by |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `spv` | `double_array_2_by_3_parameter` | [out] pv-vector: p scaled by s1, v scaled by s2 |

```c
void eraS2xpv ( double s1 , double s2 , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2xpv`](../astro.lm2#L1329):**

```lm2
astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [s2xpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-3)

Source: [erfa.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517) · [s2xpv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2xpv.c#L14) · [s2xpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2xpv.c#L12) · [s2xpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2xpv.c#L13) · [s2xpv.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2xpv.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_790e032e5187fc2c"></a>
## `eraSepp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double_array_3_parameter` | [in] first p-vector (not necessarily unit length) |
| `b` | `double_array_3_parameter` | [in] second p-vector (not necessarily unit length) |

**LMX result type:** `double`.

```c
double eraSepp ( double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraSepp`](../astro.lm2#L513):**

```lm2
astro\erfa\eraSepp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sepp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-3)

Source: [erfa.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487) · [sepp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sepp.c#L12) · [sepp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sepp.c#L13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_72017a131272651b"></a>
## `eraSeps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `al` | `double` | [in] first longitude (radians) |
| `ap` | `double` | [in] first latitude (radians) |
| `bl` | `double` | [in] second longitude (radians) |
| `bp` | `double` | [in] second latitude (radians) |

**LMX result type:** `double`.

```c
double eraSeps ( double al , double ap , double bl , double bp )
```

**Native result:** `double`.

**Call shape [`eraSeps`](../astro.lm2#L40):**

```lm2
astro\erfa\eraSeps(input_al input_ap input_bl input_bp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [seps.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-3)

Source: [erfa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488) · [seps.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/seps.c#L12) · [seps.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/seps.c#L13) · [seps.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/seps.c#L14) · [seps.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/seps.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ad160e1e554f91c6"></a>
## `eraSetLeapSeconds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `leapseconds` | `@eraLEAPSECOND` | [in] Array of year, month, TAI minus UTC |
| `count` | `int` | [in] Number of entries. If <= 0, causes a reset of the table to the built-in version. |

```c
void eraSetLeapSeconds ( eraLEAPSECOND * leapseconds , int count )
```

**Native result:** `void`.

**Call shape [`eraSetLeapSeconds`](../astro.lm2#L3765):**

```lm2
astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [erfadatextra.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-49)

Source: [erfaextra.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75) · [erfadatextra.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfadatextra.c#L55) · [erfadatextra.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfadatextra.c#L54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_829cb52971946b97"></a>
## `eraSofaVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * eraSofaVersion ( void )
```

* Returns the orresponding SOFA version * as defined in configure.ac * in string format

**Native result:** `const char *`.

**Call shape [`eraSofaVersion`](../astro.lm2#L3775):**

```lm2
astro\erfa\eraSofaVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [erfaversion.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-40)

Source: [erfaextra.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L57) · [erfaextra.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ad401db7ee77dc28"></a>
## `eraSp00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |

**LMX result type:** `double`.

```c
double eraSp00 ( double date1 , double date2 )
```

**Native result:** `double`.

**Call shape [`eraSp00`](../astro.lm2#L117):**

```lm2
astro\erfa\eraSp00(input_date1 input_date2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=en#line-4)

Source: [erfa.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294) · [sp00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sp00.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_03ba7de34033ed33"></a>
## `eraStarpm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ra1` | `double` | [in] right ascension (radians), before |
| `dec1` | `double` | [in] declination (radians), before |
| `pmr1` | `double` | [in] RA proper motion (radians/year), before |
| `pmd1` | `double` | [in] Dec proper motion (radians/year), before |
| `px1` | `double` | [in] parallax (arcseconds), before |
| `rv1` | `double` | [in] radial velocity (km/s, +ve = receding), before |
| `ep1a` | `double` | [in] "before" epoch, part A |
| `ep1b` | `double` | [in] "before" epoch, part B |
| `ep2a` | `double` | [in] "after" epoch, part A |
| `ep2b` | `double` | [in] "after" epoch, part B |
| `ra2` | `@double` | [out] right ascension (radians), after |
| `dec2` | `@double` | [out] declination (radians), after |
| `pmr2` | `@double` | [out] RA proper motion (radians/year), after |
| `pmd2` | `@double` | [out] Dec proper motion (radians/year), after |
| `px2` | `@double` | [out] parallax (arcseconds), after |
| `rv2` | `@double` | [out] radial velocity (km/s, +ve = receding), after |

**LMX result type:** `int`.

```c
int eraStarpm ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )
```

**Native result:** `int`.

**Call shape [`eraStarpm`](../astro.lm2#L2048):**

```lm2
astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [starpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-4)

Source: [erfa.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359) · [starpm.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L18) · [starpm.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L30) · [starpm.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L23) · [starpm.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L24) · [starpm.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L25) · [starpm.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L26) · [starpm.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L20) · [starpm.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L32) · [starpm.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L19) · [starpm.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L31) · [starpm.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L21) · [starpm.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L33) · [starpm.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L17) · [starpm.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L29) · [starpm.c:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L22) · [starpm.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e1de34387e2598da"></a>
## `eraStarpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ra` | `double` | [in] right ascension (radians) |
| `dec` | `double` | [in] declination (radians) |
| `pmr` | `double` | [in] RA proper motion (radians/year) |
| `pmd` | `double` | [in] Dec proper motion (radians/year) |
| `px` | `double` | [in] parallax (arcseconds) |
| `rv` | `double` | [in] radial velocity (km/s, positive = receding) |
| `pv` | `double_array_2_by_3_parameter` | [out] pv-vector (au, au/day) |

**LMX result type:** `int`.

```c
int eraStarpv ( double ra , double dec , double pmr , double pmd , double px , double rv , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraStarpv`](../astro.lm2#L1828):**

```lm2
astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [starpv.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-4)

Source: [erfa.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324) · [starpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L16) · [starpv.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L18) · [starpv.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L17) · [starpv.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L23) · [starpv.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L19) · [starpv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L15) · [starpv.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3e7ffb75bee67400"></a>
## `eraSxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | [in] scalar |
| `p` | `double_array_3_parameter` | [in] p-vector |
| `sp` | `double_array_3_parameter` | [out] s * p |

```c
void eraSxp ( double s , double p [ 3 ] , double sp [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraSxp`](../astro.lm2#L1245):**

```lm2
astro\erfa\eraSxp(input_s input_p input_sp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-3)

Source: [erfa.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518) · [sxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxp.c#L13) · [sxp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxp.c#L12) · [sxp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxp.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_013c165b836e2c08"></a>
## `eraSxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | [in] scalar |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `spv` | `double_array_2_by_3_parameter` | [out] s * pv |

```c
void eraSxpv ( double s , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraSxpv`](../astro.lm2#L1136):**

```lm2
astro\erfa\eraSxpv(input_s input_pv input_spv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-3)

Source: [erfa.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519) · [sxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxpv.c#L13) · [sxpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxpv.c#L12) · [sxpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxpv.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_720b0ecd03d398dd"></a>
## `eraTaitt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tai1` | `double` | [in] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `double` | [in] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tt1` | `@double` | [out] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `@double` | [out] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |

**LMX result type:** `int`.

```c
int eraTaitt ( double tai1 , double tai2 , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Call shape [`eraTaitt`](../astro.lm2#L3143):**

```lm2
astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [taitt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-4)

Source: [erfa.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398) · [taitt.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taitt.c#L14) · [taitt.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taitt.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_69e08451d8750d34"></a>
## `eraTaiut1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tai1` | `double` | [in] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `double` | [in] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `dta` | `double` | [in] UT1-TAI in seconds |
| `ut11` | `@double` | [out] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `@double` | [out] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |

**LMX result type:** `int`.

```c
int eraTaiut1 ( double tai1 , double tai2 , double dta , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Call shape [`eraTaiut1`](../astro.lm2#L2874):**

```lm2
astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [taiut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-4)

Source: [erfa.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399) · [taiut1.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiut1.c#L16) · [taiut1.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiut1.c#L15) · [taiut1.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiut1.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_da4fad6d481de084"></a>
## `eraTaiutc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tai1` | `double` | [in] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `double` | [in] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `utc1` | `@double` | [out] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `@double` | [out] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |

**LMX result type:** `int`.

```c
int eraTaiutc ( double tai1 , double tai2 , double * utc1 , double * utc2 )
```

**Native result:** `int`.

**Call shape [`eraTaiutc`](../astro.lm2#L3158):**

```lm2
astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [taiutc.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-3)

Source: [erfa.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401) · [taiutc.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiutc.c#L13) · [taiutc.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiutc.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2bf88bd9a8ffa433"></a>
## `eraTcbtdb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tcb1` | `double` | [in] First part of TCB as a 2-part Julian Date; the date is `tcb1 + tcb2`. |
| `tcb2` | `double` | [in] Second part of TCB as a 2-part Julian Date; the date is `tcb1 + tcb2`. |
| `tdb1` | `@double` | [out] First part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `tdb2` | `@double` | [out] Second part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |

**LMX result type:** `int`.

```c
int eraTcbtdb ( double tcb1 , double tcb2 , double * tdb1 , double * tdb2 )
```

**Native result:** `int`.

**Call shape [`eraTcbtdb`](../astro.lm2#L3173):**

```lm2
astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tcbtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-4)

Source: [erfa.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402) · [tcbtdb.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcbtdb.c#L14) · [tcbtdb.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcbtdb.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_100cca20ceb1c1db"></a>
## `eraTcgtt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tcg1` | `double` | [in] First part of TCG as a 2-part Julian Date; the date is `tcg1 + tcg2`. |
| `tcg2` | `double` | [in] Second part of TCG as a 2-part Julian Date; the date is `tcg1 + tcg2`. |
| `tt1` | `@double` | [out] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `@double` | [out] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |

**LMX result type:** `int`.

```c
int eraTcgtt ( double tcg1 , double tcg2 , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Call shape [`eraTcgtt`](../astro.lm2#L3188):**

```lm2
astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tcgtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-4)

Source: [erfa.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403) · [tcgtt.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcgtt.c#L14) · [tcgtt.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcgtt.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_77b21084c415350d"></a>
## `eraTdbtcb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tdb1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `tdb2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `tcb1` | `@double` | [out] First part of TCB as a 2-part Julian Date; the date is `tcb1 + tcb2`. |
| `tcb2` | `@double` | [out] Second part of TCB as a 2-part Julian Date; the date is `tcb1 + tcb2`. |

**LMX result type:** `int`.

```c
int eraTdbtcb ( double tdb1 , double tdb2 , double * tcb1 , double * tcb2 )
```

**Native result:** `int`.

**Call shape [`eraTdbtcb`](../astro.lm2#L3203):**

```lm2
astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tdbtcb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-4)

Source: [erfa.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404) · [tdbtcb.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtcb.c#L17) · [tdbtcb.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtcb.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9114d3b4d1f7bdd8"></a>
## `eraTdbtt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tdb1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `tdb2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `dtr` | `double` | [in] TDB-TT in seconds |
| `tt1` | `@double` | [out] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `@double` | [out] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |

**LMX result type:** `int`.

```c
int eraTdbtt ( double tdb1 , double tdb2 , double dtr , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Call shape [`eraTdbtt`](../astro.lm2#L2891):**

```lm2
astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tdbtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-4)

Source: [erfa.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405) · [tdbtt.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtt.c#L16) · [tdbtt.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtt.c#L15) · [tdbtt.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtt.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1466c81d2dad6cc5"></a>
## `eraTf2a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `char` | [in] sign: '-' = negative, otherwise positive |
| `ihour` | `int` | [in] hours |
| `imin` | `int` | [in] minutes |
| `sec` | `double` | [in] seconds |
| `rad` | `@double` | [out] angle in radians |

**LMX result type:** `int`.

```c
int eraTf2a ( char s , int ihour , int imin , double sec , double * rad )
```

**Native result:** `int`.

**Call shape [`eraTf2a`](../astro.lm2#L623):**

```lm2
astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tf2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-5)

Source: [erfa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449) · [tf2a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L15) · [tf2a.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L16) · [tf2a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L20) · [tf2a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L14) · [tf2a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6a25e7f41335fe72"></a>
## `eraTf2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `char` | [in] sign: '-' = negative, otherwise positive |
| `ihour` | `int` | [in] hours |
| `imin` | `int` | [in] minutes |
| `sec` | `double` | [in] seconds |
| `days` | `@double` | [out] interval in days |

**LMX result type:** `int`.

```c
int eraTf2d ( char s , int ihour , int imin , double sec , double * days )
```

**Native result:** `int`.

**Call shape [`eraTf2d`](../astro.lm2#L606):**

```lm2
astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-5)

Source: [erfa.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450) · [tf2d.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L20) · [tf2d.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L15) · [tf2d.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L16) · [tf2d.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L14) · [tf2d.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ab7954310ea5d9d6"></a>
## `eraTpors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). (radians) |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). (radians) |
| `a` | `double` | [in] star's spherical coordinates (argument 1 of the source group `a, b`). (radians) |
| `b` | `double` | [in] star's spherical coordinates (argument 2 of the source group `a, b`). (radians) |
| `a01` | `@double` | [out] tangent point's spherical coordinates, Soln. 1 (argument 1 of the source group `a01, b01`). (radians) |
| `b01` | `@double` | [out] tangent point's spherical coordinates, Soln. 1 (argument 2 of the source group `a01, b01`). (radians) |
| `a02` | `@double` | [out] tangent point's spherical coordinates, Soln. 2 (argument 1 of the source group `a02, b02`). (radians) |
| `b02` | `@double` | [out] tangent point's spherical coordinates, Soln. 2 (argument 2 of the source group `a02, b02`). (radians) |

**LMX result type:** `int`.

```c
int eraTpors ( double xi , double eta , double a , double b , double * a01 , double * b01 , double * a02 , double * b02 )
```

Astronomy/Gnomonic

**Native result:** `int`.

**Call shape [`eraTpors`](../astro.lm2#L2775):**

```lm2
astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-3)

Source: [erfa.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L430) · [erfa.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431) · [tpors.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpors.c#L16) · [tpors.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpors.c#L19) · [tpors.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpors.c#L20) · [tpors.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpors.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a55945cd2b0f7321"></a>
## `eraTporv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). |
| `v` | `double_array_3_parameter` | [in] star's direction cosines |
| `v01` | `double_array_3_parameter` | [out] tangent point's direction cosines, Solution 1 |
| `v02` | `double_array_3_parameter` | [out] tangent point's direction cosines, Solution 2 |

**LMX result type:** `int`.

```c
int eraTporv ( double xi , double eta , double v [ 3 ] , double v01 [ 3 ] , double v02 [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraTporv`](../astro.lm2#L1643):**

```lm2
astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tporv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-3)

Source: [erfa.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433) · [tporv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tporv.c#L15) · [tporv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tporv.c#L16) · [tporv.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tporv.c#L19) · [tporv.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tporv.c#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_199e0fdcff3ffb67"></a>
## `eraTpsts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). (radians) |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). (radians) |
| `a0` | `double` | [in] tangent point's spherical coordinates (argument 1 of the source group `a0, b0`). (radians) |
| `b0` | `double` | [in] tangent point's spherical coordinates (argument 2 of the source group `a0, b0`). (radians) |
| `a` | `@double` | [out] star's spherical coordinates (argument 1 of the source group `a, b`). (radians) |
| `b` | `@double` | [out] star's spherical coordinates (argument 2 of the source group `a, b`). (radians) |

```c
void eraTpsts ( double xi , double eta , double a0 , double b0 , double * a , double * b )
```

**Native result:** `void`.

**Call shape [`eraTpsts`](../astro.lm2#L2683):**

```lm2
astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpsts.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-3)

Source: [erfa.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435) · [tpsts.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpsts.c#L19) · [tpsts.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpsts.c#L16) · [tpsts.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpsts.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a3f84e6700c045c"></a>
## `eraTpstv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). |
| `v0` | `double_array_3_parameter` | [in] tangent point's direction cosines |
| `v` | `double_array_3_parameter` | [out] star's direction cosines |

```c
void eraTpstv ( double xi , double eta , double v0 [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTpstv`](../astro.lm2#L1658):**

```lm2
astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpstv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-3)

Source: [erfa.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437) · [tpstv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpstv.c#L14) · [tpstv.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpstv.c#L18) · [tpstv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpstv.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fccf0ba41cb92f11"></a>
## `eraTpxes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] star's spherical coordinates (argument 1 of the source group `a, b`). (radians) |
| `b` | `double` | [in] star's spherical coordinates (argument 2 of the source group `a, b`). (radians) |
| `a0` | `double` | [in] tangent point's spherical coordinates (argument 1 of the source group `a0, b0`). (radians) |
| `b0` | `double` | [in] tangent point's spherical coordinates (argument 2 of the source group `a0, b0`). (radians) |
| `xi` | `@double` | [out] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). (radians) |
| `eta` | `@double` | [out] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). (radians) |

**LMX result type:** `int`.

```c
int eraTpxes ( double a , double b , double a0 , double b0 , double * xi , double * eta )
```

**Native result:** `int`.

**Call shape [`eraTpxes`](../astro.lm2#L2574):**

```lm2
astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpxes.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-3)

Source: [erfa.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438) · [tpxes.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxes.c#L15) · [tpxes.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxes.c#L16) · [tpxes.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxes.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2748d3262367a39b"></a>
## `eraTpxev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `double_array_3_parameter` | [in] direction cosines of star |
| `v0` | `double_array_3_parameter` | [in] direction cosines of tangent point |
| `xi` | `@double` | [out] tangent plane coordinates of star (argument 1 of the source group `xi, eta`). |
| `eta` | `@double` | [out] tangent plane coordinates of star (argument 2 of the source group `xi, eta`). |

**LMX result type:** `int`.

```c
int eraTpxev ( double v [ 3 ] , double v0 [ 3 ] , double * xi , double * eta )
```

**Native result:** `int`.

**Call shape [`eraTpxev`](../astro.lm2#L1054):**

```lm2
astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpxev.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-3)

Source: [erfa.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440) · [tpxev.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxev.c#L18) · [tpxev.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxev.c#L14) · [tpxev.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxev.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fe6e091c5096977d"></a>
## `eraTr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix |
| `rt` | `double_array_3_by_3_parameter` | [out] transpose |

```c
void eraTr ( double r [ 3 ] [ 3 ] , double rt [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTr`](../astro.lm2#L427):**

```lm2
astro\erfa\eraTr(input_r input_rt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-3)

Source: [erfa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472) · [tr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tr.c#L12) · [tr.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tr.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e40fc85faea00690"></a>
## `eraTrxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix |
| `p` | `double_array_3_parameter` | [in] p-vector |
| `trp` | `double_array_3_parameter` | [out] r^T * p |

```c
void eraTrxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double trp [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTrxp`](../astro.lm2#L941):**

```lm2
astro\erfa\eraTrxp(input_r input_p input_trp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [trxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-3)

Source: [erfa.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477) · [trxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxp.c#L13) · [trxp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxp.c#L12) · [trxp.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxp.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_39e7252d42c6300e"></a>
## `eraTrxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [in] r-matrix |
| `pv` | `double_array_2_by_3_parameter` | [in] pv-vector |
| `trpv` | `double_array_2_by_3_parameter` | [out] r^T * pv |

```c
void eraTrxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double trpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTrxpv`](../astro.lm2#L893):**

```lm2
astro\erfa\eraTrxpv(input_r input_pv input_trpv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [trxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-3)

Source: [erfa.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478) · [trxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxpv.c#L13) · [trxpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxpv.c#L12) · [trxpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxpv.c#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4b2d637c0c9698ed"></a>
## `eraTttai`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tt1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tai1` | `@double` | [out] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `@double` | [out] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |

**LMX result type:** `int`.

```c
int eraTttai ( double tt1 , double tt2 , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Call shape [`eraTttai`](../astro.lm2#L3218):**

```lm2
astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tttai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-4)

Source: [erfa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407) · [tttai.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttai.c#L17) · [tttai.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttai.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e1226554e9e2cfe1"></a>
## `eraTttcg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tt1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tcg1` | `@double` | [out] First part of TCG as a 2-part Julian Date; the date is `tcg1 + tcg2`. |
| `tcg2` | `@double` | [out] Second part of TCG as a 2-part Julian Date; the date is `tcg1 + tcg2`. |

**LMX result type:** `int`.

```c
int eraTttcg ( double tt1 , double tt2 , double * tcg1 , double * tcg2 )
```

**Native result:** `int`.

**Call shape [`eraTttcg`](../astro.lm2#L3233):**

```lm2
astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tttcg.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-4)

Source: [erfa.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408) · [tttcg.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttcg.c#L17) · [tttcg.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttcg.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1cb9cb9f27cba9bc"></a>
## `eraTttdb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tt1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `dtr` | `double` | [in] TDB-TT in seconds |
| `tdb1` | `@double` | [out] First part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |
| `tdb2` | `@double` | [out] Second part of TDB as a 2-part Julian Date; the date is `tdb1 + tdb2`. |

**LMX result type:** `int`.

```c
int eraTttdb ( double tt1 , double tt2 , double dtr , double * tdb1 , double * tdb2 )
```

**Native result:** `int`.

**Call shape [`eraTttdb`](../astro.lm2#L2925):**

```lm2
astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tttdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-4)

Source: [erfa.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409) · [tttdb.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttdb.c#L16) · [tttdb.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttdb.c#L19) · [tttdb.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttdb.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0544b8941b15bf93"></a>
## `eraTtut1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tt1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `dt` | `double` | [in] TT-UT1 in seconds |
| `ut11` | `@double` | [out] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `@double` | [out] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |

**LMX result type:** `int`.

```c
int eraTtut1 ( double tt1 , double tt2 , double dt , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Call shape [`eraTtut1`](../astro.lm2#L2908):**

```lm2
astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-4)

Source: [erfa.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411) · [ttut1.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ttut1.c#L16) · [ttut1.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ttut1.c#L15) · [ttut1.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ttut1.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f9f4c81d988afe20"></a>
## `eraUt1tai`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ut11` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `dta` | `double` | [in] UT1-TAI in seconds |
| `tai1` | `@double` | [out] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `@double` | [out] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |

**LMX result type:** `int`.

```c
int eraUt1tai ( double ut11 , double ut12 , double dta , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Call shape [`eraUt1tai`](../astro.lm2#L2959):**

```lm2
astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ut1tai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-4)

Source: [erfa.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413) · [ut1tai.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tai.c#L16) · [ut1tai.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tai.c#L19) · [ut1tai.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tai.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d352980bb2e0c9e8"></a>
## `eraUt1tt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ut11` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `dt` | `double` | [in] TT-UT1 in seconds |
| `tt1` | `@double` | [out] First part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |
| `tt2` | `@double` | [out] Second part of TT as a 2-part Julian Date; the date is `tt1 + tt2`. |

**LMX result type:** `int`.

```c
int eraUt1tt ( double ut11 , double ut12 , double dt , double * tt1 , double * tt2 )
```

**Native result:** `int`.

**Call shape [`eraUt1tt`](../astro.lm2#L2942):**

```lm2
astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ut1tt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-4)

Source: [erfa.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415) · [ut1tt.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tt.c#L16) · [ut1tt.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tt.c#L19) · [ut1tt.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tt.c#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f3b8a0f419dad119"></a>
## `eraUt1utc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ut11` | `double` | [in] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `double` | [in] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `dut1` | `double` | [in] Delta UT1: UT1-UTC in seconds |
| `utc1` | `@double` | [out] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `@double` | [out] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |

**LMX result type:** `int`.

```c
int eraUt1utc ( double ut11 , double ut12 , double dut1 , double * utc1 , double * utc2 )
```

**Native result:** `int`.

**Call shape [`eraUt1utc`](../astro.lm2#L2976):**

```lm2
astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ut1utc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-4)

Source: [erfa.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417) · [ut1utc.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1utc.c#L16) · [ut1utc.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1utc.c#L15) · [ut1utc.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1utc.c#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_43b09af049d9ef69"></a>
## `eraUtctai`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `tai1` | `@double` | [out] First part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |
| `tai2` | `@double` | [out] Second part of TAI as a 2-part Julian Date; the date is `tai1 + tai2`. |

**LMX result type:** `int`.

```c
int eraUtctai ( double utc1 , double utc2 , double * tai1 , double * tai2 )
```

**Native result:** `int`.

**Call shape [`eraUtctai`](../astro.lm2#L3248):**

```lm2
astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utctai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-4)

Source: [erfa.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419) · [utctai.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utctai.c#L17) · [utctai.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utctai.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d4f8240129e0d054"></a>
## `eraUtcut1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `utc1` | `double` | [in] First part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `utc2` | `double` | [in] Second part of UTC as a 2-part quasi Julian Date; the date is `utc1 + utc2`. |
| `dut1` | `double` | [in] Delta UT1 = UT1-UTC in seconds |
| `ut11` | `@double` | [out] First part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |
| `ut12` | `@double` | [out] Second part of UT1 as a 2-part Julian Date; the date is `ut11 + ut12`. |

**LMX result type:** `int`.

```c
int eraUtcut1 ( double utc1 , double utc2 , double dut1 , double * ut11 , double * ut12 )
```

**Native result:** `int`.

**Call shape [`eraUtcut1`](../astro.lm2#L2993):**

```lm2
astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utcut1.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-3)

Source: [erfa.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420) · [utcut1.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utcut1.c#L15) · [utcut1.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utcut1.c#L18) · [utcut1.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utcut1.c#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a3fc426a4cda2cba"></a>
## `eraVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * eraVersion ( void )
```

* Returns the package version * as defined in configure.ac * in string format

config.h defines the version information macros;
it is auto-generated in the autotools build process.
without it, the macros have to be defined explicitly
in the call to the compiler.

**Native result:** `const char *`.

**Call shape [`eraVersion`](../astro.lm2#L3781):**

```lm2
astro\erfa\eraVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [erfaversion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-20)

Source: [erfaversion.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaversion.c#L9) · [erfaextra.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L29) · [erfaextra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b4865be6302a62a2"></a>
## `eraVersionMajor`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMajor ( void )
```

* Returns the package major version * as defined in configure.ac * as integer

**Native result:** `int`.

**Call shape [`eraVersionMajor`](../astro.lm2#L3790):**

```lm2
astro\erfa\eraVersionMajor()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [erfaversion.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-25)

Source: [erfaextra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L36) · [erfaextra.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fdd537f651c29220"></a>
## `eraVersionMicro`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMicro ( void )
```

* Returns the package micro version * as defined in configure.ac * as integer

**Native result:** `int`.

**Call shape [`eraVersionMicro`](../astro.lm2#L3796):**

```lm2
astro\erfa\eraVersionMicro()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [erfaversion.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-35)

Source: [erfaextra.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L50) · [erfaextra.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1912fd28910e6539"></a>
## `eraVersionMinor`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMinor ( void )
```

* Returns the package minor version * as defined in configure.ac * as integer

**Native result:** `int`.

**Call shape [`eraVersionMinor`](../astro.lm2#L3802):**

```lm2
astro\erfa\eraVersionMinor()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [erfaversion.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-30)

Source: [erfaextra.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L43) · [erfaextra.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d9a2cc0853c4b5fc"></a>
## `eraXy06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `@double` | [out] CIP X,Y coordinates (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] CIP X,Y coordinates (argument 2 of the source group `x, y`). |

```c
void eraXy06 ( double date1 , double date2 , double * x , double * y )
```

**Native result:** `void`.

**Call shape [`eraXy06`](../astro.lm2#L3099):**

```lm2
astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xy06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-4)

Source: [erfa.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295) · [xy06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xy06.c#L14) · [xy06.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xy06.c#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_13024ac1d68b8a86"></a>
## `eraXys00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `@double` | [out] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `s` | `@double` | [out] the CIO locator s |

```c
void eraXys00a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Call shape [`eraXys00a`](../astro.lm2#L3281):**

```lm2
astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xys00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-3)

Source: [erfa.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296) · [xys00a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00a.c#L15) · [xys00a.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00a.c#L19) · [xys00a.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00a.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ab74c5ba44fee39c"></a>
## `eraXys00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `@double` | [out] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `s` | `@double` | [out] the CIO locator s |

```c
void eraXys00b ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Call shape [`eraXys00b`](../astro.lm2#L3290):**

```lm2
astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xys00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-3)

Source: [erfa.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298) · [xys00b.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00b.c#L15) · [xys00b.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00b.c#L19) · [xys00b.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00b.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_436c8f93896a53b3"></a>
## `eraXys06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `x` | `@double` | [out] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `@double` | [out] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `s` | `@double` | [out] the CIO locator s |

```c
void eraXys06a ( double date1 , double date2 , double * x , double * y , double * s )
```

**Native result:** `void`.

**Call shape [`eraXys06a`](../astro.lm2#L3299):**

```lm2
astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xys06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-3)

Source: [erfa.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300) · [xys06a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys06a.c#L15) · [xys06a.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys06a.c#L19) · [xys06a.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys06a.c#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4066e082bc59350a"></a>
## `eraZp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `double_array_3_parameter` | [out] zero p-vector |

```c
void eraZp ( double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZp`](../astro.lm2#L530):**

```lm2
astro\erfa\eraZp(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=en#line-3)

Source: [erfa.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466) · [zp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zp.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5d0bd9d99c1e60d3"></a>
## `eraZpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `double_array_2_by_3_parameter` | [out] zero pv-vector |

```c
void eraZpv ( double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZpv`](../astro.lm2#L403):**

```lm2
astro\erfa\eraZpv(input_pv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=en#line-3)

Source: [erfa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467) · [zpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zpv.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b944969d956b00fb"></a>
## `eraZr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double_array_3_by_3_parameter` | [out] r-matrix |

```c
void eraZr ( double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZr`](../astro.lm2#L441):**

```lm2
astro\erfa\eraZr(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=en#line-3)

Source: [erfa.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468) · [zr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zr.c#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)
