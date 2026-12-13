# science_extra:erfa — method reference

Pinned source version: `2.0.1`. License: BSD-3-Clause (ERFA/SOFA-derived notice retained).

<a id="example"></a>
## LMX example · `eraAnp`

Express an angle of −0.1 radians within one turn starting at zero.

```lm2
PositiveAngle:
    return: double
    run:
        double: radians := -0.1
        return: astro\erfa\eraAnp(radians)
```

Adding a full turn gives about 6.183 radians without changing the direction.

[`eraAnp`](#method-capi_d75e5c4f7bf302fb)

## Practical examples

- [A calendar date and Julian day](#scenario-more_science_calendar_julian_day)

## Function examples

[`eraAnpm`](#worked-capi_f8c98d4361137977) · [`eraEpb`](#worked-capi_cff463e139ba6d73) · [`eraEpj`](#worked-capi_2d019c8fcddcccef) · [`eraEpv00`](#worked-capi_a181ee2fab5178d3)

[`eraFad03`](#worked-capi_22047e155dbb40be) · [`eraFk5hip`](#worked-capi_8e7131031ffefe61) · [`eraS00a`](#worked-capi_0afe551e5626306b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_bde448c0023b3706"></a>
## `eraA2af`

VectorMatrix/AngleOps

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `angle` | `double` | [in] angle in radians |
| `sign` | `@char` | [out] '+' or '-' |
| `idmsf` | `@[]int` | [out] degrees, arcminutes, arcseconds, fraction |

```c
void eraA2af ( int ndp , double angle , char * sign , int idmsf [ 4 ] )
```

**Native result:** `void`.

**Call shape [`eraA2af`](../astro.lm2#L3657):**

```lm2
astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
```

**C implementation:** [a2af.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-4)

Source: [erfa.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-442) · [LMX adapter: astro.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3646) · [erfa.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-443) · [LMX adapter: astro.lm2:3646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3646) · [a2af.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-14) · [a2af.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-18) · [a2af.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-13) · [a2af.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3ea308b92df3baa5"></a>
## `eraA2tf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `angle` | `double` | [in] angle in radians |
| `sign` | `@char` | [out] '+' or '-' |
| `ihmsf` | `@[]int` | [out] hours, minutes, seconds, fraction |

```c
void eraA2tf ( int ndp , double angle , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Call shape [`eraA2tf`](../astro.lm2#L3671):**

```lm2
astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
```

**C implementation:** [a2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-4)

Source: [erfa.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-444) · [LMX adapter: astro.lm2:3661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3661) · [a2tf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-14) · [a2tf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-18) · [a2tf.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-13) · [a2tf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ff365e3a0423b5da"></a>
## `eraAb`

Astronomy/Astrometry

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pnat` | `@[]double` | [in] natural direction to the source (unit vector) |
| `v` | `@[]double` | [in] observer barycentric velocity in units of c |
| `s` | `double` | [in] distance between the Sun and the observer (au) |
| `bm1` | `double` | [in] sqrt(1-\|v\|^2): reciprocal of Lorenz factor |
| `ppr` | `@[]double` | [out] proper direction to source (unit vector) |

```c
void eraAb ( double pnat [ 3 ] , double v [ 3 ] , double s , double bm1 , double ppr [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraAb`](../astro.lm2#L1023):**

```lm2
astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
```

**C implementation:** [ab.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-4)

Source: [erfa.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-60) · [LMX adapter: astro.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1010) · [erfa.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-61) · [LMX adapter: astro.lm2:1010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1010) · [ab.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-18) · [ab.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-15) · [ab.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-21) · [ab.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-17) · [ab.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f1f961242d064650"></a>
## `eraAe2hd`

Astronomy/HorizonEquatorial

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

**Native result:** `void`.

**Call shape [`eraAe2hd`](../astro.lm2#L2793):**

```lm2
astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
```

**C implementation:** [ae2hd.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-3)

Source: [erfa.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-423) · [LMX adapter: astro.lm2:2780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2780) · [erfa.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-424) · [LMX adapter: astro.lm2:2780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2780) · [ae2hd.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-14) · [ae2hd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-20) · [ae2hd.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-15) · [ae2hd.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-19) · [ae2hd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-16)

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

**C implementation:** [af2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-5)

Source: [erfa.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-445) · [LMX adapter: astro.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-576) · [af2a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-17) · [af2a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-16) · [af2a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-15) · [af2a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-20) · [af2a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-14)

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

Expected result — `6.183185307179587`.

**Call shape [`eraAnp`](../astro.lm2#L12):**

```lm2
astro\erfa\eraAnp(input_a)
```

**C implementation:** [anp.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=en#line-4)

Source: [erfa.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-446) · [LMX adapter: astro.lm2:7](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-7) · [anp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=en#line-13)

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

<a id="worked-capi_f8c98d4361137977"></a>
**LMX example · `eraAnpm`**

Measure how far the result of `eraAnpm` lies from `reference`.

```lm2
double: observed := astro\erfa\eraAnpm(a)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [anpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=en#line-4)

Source: [erfa.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-447) · [LMX adapter: astro.lm2:7](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-7) · [anpm.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9641288de014e81e"></a>
## `eraApcg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `@[][3]double` | [in] Earth barycentric pos/vel (au, au/day) |
| `ehp` | `@[]double` | [in] Earth heliocentric position (au) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcg ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcg`](../astro.lm2#L1410):**

```lm2
astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
```

**C implementation:** [apcg.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-3)

Source: [erfa.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-63) · [LMX adapter: astro.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1398) · [apcg.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-26) · [apcg.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-20) · [apcg.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-21) · [apcg.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-22) · [apcg.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-23)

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

**C implementation:** [apcg13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-3)

Source: [erfa.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-66) · [LMX adapter: astro.lm2:3421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3421) · [apcg13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-23) · [apcg13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-19) · [apcg13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b1ce12b61a28f528"></a>
## `eraApci`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `@[][3]double` | [in] Earth barycentric position/velocity (au, au/day) |
| `ehp` | `@[]double` | [in] Earth heliocentric position (au) |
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

**C implementation:** [apci.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-3)

Source: [erfa.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-67) · [LMX adapter: astro.lm2:1375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1375) · [apci.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-30) · [apci.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-22) · [apci.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-23) · [apci.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-24) · [apci.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-25) · [apci.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-27) · [apci.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-26)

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

**C implementation:** [apci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-3)

Source: [erfa.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-71) · [LMX adapter: astro.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3467) · [apci13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-24) · [apci13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-20) · [apci13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-21) · [apci13.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2cabe8723cb5562f"></a>
## `eraApco`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `ebpv` | `@[][3]double` | [in] Earth barycentric PV (au, au/day, Note 2) |
| `ehp` | `@[]double` | [in] Earth heliocentric P (au, Note 2) |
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

**C implementation:** [apco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-4)

Source: [erfa.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-73) · [LMX adapter: astro.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1334) · [apco.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-39) · [apco.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-23) · [apco.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-24) · [apco.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-25) · [apco.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-26) · [apco.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-30) · [apco.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-32) · [apco.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-31) · [apco.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-35) · [apco.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-36) · [apco.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-28) · [apco.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-34) · [apco.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-29) · [apco.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-27) · [apco.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-33)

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

**C implementation:** [apco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-4)

Source: [erfa.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-80) · [LMX adapter: astro.lm2:2099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2099) · [apco13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-37) · [apco13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-26) · [apco13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-27) · [apco13.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-54) · [apco13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-29) · [apco13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-28) · [apco13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-31) · [apco13.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-33) · [apco13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-32) · [apco13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-24) · [apco13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-25) · [apco13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-34) · [apco13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_11f913ec19c559ef"></a>
## `eraApcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `pv` | `@[][3]double` | [in] observer's geocentric pos/vel (m, m/s) |
| `ebpv` | `@[][3]double` | [in] Earth barycentric PV (au, au/day) |
| `ehp` | `@[]double` | [in] Earth heliocentric P (au) |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcs ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcs`](../astro.lm2#L1298):**

```lm2
astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
```

**C implementation:** [apcs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-4)

Source: [erfa.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-84) · [LMX adapter: astro.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1284) · [apcs.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-29) · [apcs.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-22) · [apcs.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-23) · [apcs.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-25) · [apcs.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-26) · [apcs.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b997d9b7d2b39929"></a>
## `eraApcs13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TDB as a 2-part Julian Date; the date is `date1 + date2`. |
| `pv` | `@[][3]double` | [in] observer's geocentric pos/vel |
| `astrom` | `@eraASTROM` | [out] star-independent astrometry parameters: |

```c
void eraApcs13 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , eraASTROM * astrom )
```

**Native result:** `void`.

**Call shape [`eraApcs13`](../astro.lm2#L1425):**

```lm2
astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
```

**C implementation:** [apcs13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-3)

Source: [erfa.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-87) · [LMX adapter: astro.lm2:1415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1415) · [apcs13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-24) · [apcs13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-19) · [apcs13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-20) · [apcs13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-21)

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

**C implementation:** [aper.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-3)

Source: [erfa.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-89) · [LMX adapter: astro.lm2:3583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3583) · [aper.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-14) · [aper.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-13)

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

**C implementation:** [aper13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-3)

Source: [erfa.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-90) · [LMX adapter: astro.lm2:3433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3433) · [aper13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-15) · [aper13.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-13) · [aper13.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-14)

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

**C implementation:** [apio.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-4)

Source: [erfa.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-91) · [LMX adapter: astro.lm2:2225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2225) · [apio.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-29) · [apio.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-21) · [apio.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-23) · [apio.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-22) · [apio.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-25) · [apio.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-26) · [apio.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-19) · [apio.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-20) · [apio.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-24)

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

**C implementation:** [apio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-4)

Source: [erfa.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-95) · [LMX adapter: astro.lm2:2191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2191) · [apio13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-32) · [apio13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-21) · [apio13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-22) · [apio13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-24) · [apio13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-23) · [apio13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-26) · [apio13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-28) · [apio13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-27) · [apio13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-19) · [apio13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-20) · [apio13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-29) · [apio13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-25)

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

**C implementation:** [atcc13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-3)

Source: [erfa.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-99) · [LMX adapter: astro.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2281) · [atcc13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-26) · [atcc13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-22) · [atcc13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-23) · [atcc13.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-17) · [atcc13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-19) · [atcc13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-18) · [atcc13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-20) · [atcc13.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-16) · [atcc13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-21)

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

**C implementation:** [atccq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-3)

Source: [erfa.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-103) · [LMX adapter: astro.lm2:2467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2467) · [atccq.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-29) · [atccq.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-48) · [atccq.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-24) · [atccq.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-26) · [atccq.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-25) · [atccq.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-27) · [atccq.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-28)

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

**C implementation:** [atci13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-3)

Source: [erfa.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-106) · [LMX adapter: astro.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2252) · [atci13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-21) · [atci13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-22) · [atci13.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-16) · [atci13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-25) · [atci13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-26) · [atci13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-18) · [atci13.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-17) · [atci13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-19) · [atci13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-15) · [atci13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-20)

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

**C implementation:** [atciq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-3)

Source: [erfa.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-110) · [LMX adapter: astro.lm2:2491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2491) · [atciq.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-28) · [atciq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-23) · [atciq.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-47) · [atciq.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-25) · [atciq.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-24) · [atciq.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-26) · [atciq.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-27)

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
| `b` | `@[]eraLDBODY` | [in] data for each of the n bodies: |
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

**C implementation:** [atciqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-3)

Source: [erfa.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-113) · [LMX adapter: astro.lm2:2438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2438) · [atciqn.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-32) · [atciqn.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-50) · [atciqn.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-27) · [atciqn.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-56) · [atciqn.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-49) · [atciqn.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-29) · [atciqn.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-28) · [atciqn.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-30) · [atciqn.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-31)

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

**C implementation:** [atciqz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-3)

Source: [erfa.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-116) · [LMX adapter: astro.lm2:3482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3482) · [atciqz.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-24) · [atciqz.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-23) · [atciqz.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-43)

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

**C implementation:** [atco13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-4)

Source: [erfa.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-118) · [LMX adapter: astro.lm2:2135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2135) · [atco13.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-41) · [atciq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-23) · [atco13.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-174) · [atco13.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-44) · [atco13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-30) · [atco13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-31) · [atco13.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-46) · [atco13.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-33) · [atco13.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-43) · [atco13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-25) · [atco13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-32) · [atco13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-35) · [atco13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-24) · [atco13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-26) · [atco13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-37) · [atco13.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-45) · [atco13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-27) · [atco13.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-36) · [atco13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-28) · [atco13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-29) · [atco13.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-38) · [atco13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-34) · [atco13.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-42)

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

**C implementation:** [atic13.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-3)

Source: [erfa.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-125) · [LMX adapter: astro.lm2:2708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2708) · [atic13.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-14) · [atic13.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-15) · [atic13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-18) · [atic13.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-13) · [atic13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-19)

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

**C implementation:** [aticq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-3)

Source: [erfa.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-128) · [LMX adapter: astro.lm2:3498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3498) · [aticq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-21) · [aticq.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-40) · [aticq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-20)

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
| `b` | `@[]eraLDBODY` | [in] data for each of the n bodies: |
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

**C implementation:** [aticqn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-3)

Source: [erfa.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-130) · [LMX adapter: astro.lm2:3446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3446) · [aticqn.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-25) · [aticqn.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-43) · [aticqn.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-49) · [aticqn.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-24) · [aticqn.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-42)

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

**C implementation:** [atio13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-4)

Source: [erfa.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-132) · [LMX adapter: astro.lm2:2053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2053) · [atio13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-34) · [atio13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-20) · [atio13.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-37) · [atio13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-23) · [atio13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-24) · [atio13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-26) · [atio13.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-36) · [atio13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-25) · [atio13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-28) · [atio13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-30) · [atio13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-19) · [atio13.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-38) · [atio13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-29) · [atio13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-21) · [atio13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-22) · [atio13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-31) · [atio13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-27) · [atio13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-35)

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

**C implementation:** [atioq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-3)

Source: [erfa.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-138) · [LMX adapter: astro.lm2:3515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3515) · [atioq.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-40) · [atioq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-21) · [atioq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-20) · [atioq.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-43) · [atioq.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-42) · [atioq.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-19) · [atioq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-44) · [atioq.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38f8cab91a6cb835"></a>
## `eraAtoc13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const: @char` | [in] type of coordinates - "R", "H" or "A" |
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

**C implementation:** [atoc13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-4)

Source: [erfa.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-141) · [LMX adapter: astro.lm2:628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-628) · [atoc13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-35) · [atoc13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-24) · [atoc13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-25) · [atoc13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-27) · [atoc13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-20) · [atoc13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-21) · [atoc13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-26) · [atoc13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-29) · [atoc13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-31) · [atoc13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-30) · [atoc13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-19) · [atoc13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-22) · [atoc13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-23) · [atoc13.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-32) · [atoc13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4bc39aa12870d107"></a>
## `eraAtoi13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const: @char` | [in] type of coordinates - "R", "H" or "A" |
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

**C implementation:** [atoi13.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-4)

Source: [erfa.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-146) · [LMX adapter: astro.lm2:669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-669) · [atoi13.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-35) · [atoi13.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-23) · [atoi13.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-24) · [atoi13.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-26) · [atoi13.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-19) · [atoi13.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-20) · [atoi13.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-25) · [atoi13.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-28) · [atoi13.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-30) · [atoi13.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-34) · [atoi13.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-29) · [atoi13.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-18) · [atoi13.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-21) · [atoi13.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-22) · [atoi13.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-31) · [atoi13.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-27)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d852a2cf08b186c0"></a>
## `eraAtoiq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `const: @char` | [in] type of coordinates: "R", "H" or "A" |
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

**C implementation:** [atoiq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-3)

Source: [erfa.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-151) · [LMX adapter: astro.lm2:711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-711) · [atoiq.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-23) · [atoiq.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-43) · [atoiq.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-21) · [atoiq.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-22) · [atoiq.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-42) · [atoiq.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1382de5cd58da2b9"></a>
## `eraBi00`

Astronomy/PrecNutPolar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpsibi` | `@double` | [out] longitude corrections |
| `depsbi` | `@double` | [out] obliquity corrections |
| `dra` | `@double` | [out] the ICRS RA of the J2000.0 mean equinox |

```c
void eraBi00 ( double * dpsibi , double * depsbi , double * dra )
```

**Native result:** `void`.

**Call shape [`eraBi00`](../astro.lm2#L3816):**

```lm2
astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
```

**C implementation:** [bi00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=en#line-4)

Source: [erfa.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-194) · [LMX adapter: astro.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3807) · [erfa.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-195) · [LMX adapter: astro.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3807) · [bi00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=en#line-15) · [bi00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0f1392ca24809929"></a>
## `eraBp00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |

```c
void eraBp00 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraBp00`](../astro.lm2#L1603):**

```lm2
astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
```

**C implementation:** [bp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-4)

Source: [erfa.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-196) · [LMX adapter: astro.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1591) · [bp00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-14) · [bp00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-17) · [bp00.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-19) · [bp00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cae8a0298ff8d917"></a>
## `eraBp06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |

```c
void eraBp06 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraBp06`](../astro.lm2#L1612):**

```lm2
astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
```

**C implementation:** [bp06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-4)

Source: [erfa.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-198) · [LMX adapter: astro.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1591) · [bp06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-14) · [bp06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-17) · [bp06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-19) · [bp06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e6cd1feb1ba521aa"></a>
## `eraBpn2xy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rbpn` | `@[][3]double` | [in] celestial-to-true matrix |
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

**C implementation:** [bpn2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-3)

Source: [erfa.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-200) · [LMX adapter: astro.lm2:975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-975) · [bpn2xy.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-13) · [bpn2xy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0d6bcb59a4b60397"></a>
## `eraC2i00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2i00a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i00a`](../astro.lm2#L1476):**

```lm2
astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
```

**C implementation:** [c2i00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-3)

Source: [erfa.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-201) · [LMX adapter: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1468) · [c2i00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-13) · [c2i00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b926a4079219f0dd"></a>
## `eraC2i00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2i00b ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i00b`](../astro.lm2#L1483):**

```lm2
astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
```

**C implementation:** [c2i00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-3)

Source: [erfa.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-202) · [LMX adapter: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1468) · [c2i00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-13) · [c2i00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a604c98d74210608"></a>
## `eraC2i06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2i06a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2i06a`](../astro.lm2#L1490):**

```lm2
astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
```

**C implementation:** [c2i06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-3)

Source: [erfa.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-203) · [LMX adapter: astro.lm2:1468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1468) · [c2i06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-13) · [c2i06a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_eefcf8047ca96e1b"></a>
## `eraC2ibpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `@[][3]double` | [in] celestial-to-true matrix |
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2ibpn ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ibpn`](../astro.lm2#L1586):**

```lm2
astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
```

**C implementation:** [c2ibpn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-3)

Source: [erfa.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-204) · [LMX adapter: astro.lm2:1576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1576) · [c2ibpn.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-14) · [c2ibpn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-15) · [c2ibpn.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-18)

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
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2ixy ( double date1 , double date2 , double x , double y , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ixy`](../astro.lm2#L1753):**

```lm2
astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
```

**C implementation:** [c2ixy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-3)

Source: [erfa.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-206) · [LMX adapter: astro.lm2:1741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1741) · [c2ixy.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-14) · [c2ixy.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-18) · [c2ixy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3985e7f0805b1e70"></a>
## `eraC2ixys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | [in] Celestial Intermediate Pole (argument 1 of the source group `x, y`). |
| `y` | `double` | [in] Celestial Intermediate Pole (argument 2 of the source group `x, y`). |
| `s` | `double` | [in] the CIO locator s |
| `rc2i` | `@[][3]double` | [out] celestial-to-intermediate matrix |

```c
void eraC2ixys ( double x , double y , double s , double rc2i [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2ixys`](../astro.lm2#L1707):**

```lm2
astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
```

**C implementation:** [c2ixys.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-3)

Source: [erfa.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-208) · [LMX adapter: astro.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1697) · [c2ixys.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-17) · [c2ixys.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-14) · [c2ixys.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e197142b743eb051"></a>
## `eraC2s`

VectorMatrix/SphericalCartesian

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector |
| `theta` | `@double` | [out] longitude angle (radians) |
| `phi` | `@double` | [out] latitude angle (radians) |

```c
void eraC2s ( double p [ 3 ] , double * theta , double * phi )
```

**Native result:** `void`.

**Call shape [`eraC2s`](../astro.lm2#L1096):**

```lm2
astro\erfa\eraC2s(input_p input_theta input_phi)
```

**C implementation:** [c2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-3)

Source: [erfa.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-490) · [LMX adapter: astro.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1087) · [erfa.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-491) · [LMX adapter: astro.lm2:1087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1087) · [c2s.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-12) · [c2s.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-16) · [c2s.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-15)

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
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t00a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t00a`](../astro.lm2#L1869):**

```lm2
astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**C implementation:** [c2t00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-3)

Source: [erfa.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-209) · [LMX adapter: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1853) · [c2t00a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-19) · [c2t00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-14) · [c2t00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-15) · [c2t00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-16)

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
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t00b ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t00b`](../astro.lm2#L1880):**

```lm2
astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**C implementation:** [c2t00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-3)

Source: [erfa.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-211) · [LMX adapter: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1853) · [c2t00b.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-19) · [c2t00b.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-14) · [c2t00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-15) · [c2t00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-16)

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
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2t06a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2t06a`](../astro.lm2#L1891):**

```lm2
astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
```

**C implementation:** [c2t06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-3)

Source: [erfa.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-213) · [LMX adapter: astro.lm2:1853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1853) · [c2t06a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-20) · [c2t06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-15) · [c2t06a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-16) · [c2t06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_20856b3514f7a915"></a>
## `eraC2tcio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc2i` | `@[][3]double` | [in] celestial-to-intermediate matrix |
| `era` | `double` | [in] Earth rotation angle (radians) |
| `rpom` | `@[][3]double` | [in] polar-motion matrix |
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2tcio ( double rc2i [ 3 ] [ 3 ] , double era , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2tcio`](../astro.lm2#L970):**

```lm2
astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
```

**C implementation:** [c2tcio.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-3)

Source: [erfa.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-215) · [LMX adapter: astro.lm2:960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-960) · [c2tcio.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-16) · [c2tcio.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-15) · [c2tcio.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-20) · [c2tcio.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffbb72c297b40898"></a>
## `eraC2teqx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rbpn` | `@[][3]double` | [in] celestial-to-true matrix |
| `gst` | `double` | [in] Greenwich (apparent) Sidereal Time (radians) |
| `rpom` | `@[][3]double` | [in] polar-motion matrix |
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2teqx ( double rbpn [ 3 ] [ 3 ] , double gst , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2teqx`](../astro.lm2#L956):**

```lm2
astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
```

**C implementation:** [c2teqx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-3)

Source: [erfa.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-217) · [LMX adapter: astro.lm2:946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-946) · [c2teqx.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-16) · [c2teqx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-15) · [c2teqx.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-20) · [c2teqx.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-17)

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
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2tpe ( double tta , double ttb , double uta , double utb , double dpsi , double deps , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2tpe`](../astro.lm2#L1964):**

```lm2
astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
```

**C implementation:** [c2tpe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-3)

Source: [erfa.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-219) · [LMX adapter: astro.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1944) · [c2tpe.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-17) · [c2tpe.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-21) · [c2tpe.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-15) · [c2tpe.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-16) · [c2tpe.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-18)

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
| `rc2t` | `@[][3]double` | [out] celestial-to-terrestrial matrix |

```c
void eraC2txy ( double tta , double ttb , double uta , double utb , double x , double y , double xp , double yp , double rc2t [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraC2txy`](../astro.lm2#L1988):**

```lm2
astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
```

**C implementation:** [c2txy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-3)

Source: [erfa.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-222) · [LMX adapter: astro.lm2:1968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1968) · [c2txy.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-21) · [c2txy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-15) · [c2txy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-16) · [c2txy.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-17) · [c2txy.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d862494f7b336d95"></a>
## `eraCal2jd`

Astronomy/Calendars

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

**Native result:** `int`.

**Call shape [`eraCal2jd`](../astro.lm2#L3739):**

```lm2
astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
```

**C implementation:** [cal2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-4)

Source: [erfa.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-50) · [LMX adapter: astro.lm2:3725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3725) · [erfa.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-51) · [LMX adapter: astro.lm2:3725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3725) · [cal2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-17) · [cal2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-16) · [cal2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

<a id="scenario-more_science_calendar_julian_day"></a>
**A calendar date and Julian day**

Convert midnight on 1 January 2000 to a two-part Julian date. Keeping two parts preserves precision when working with small time intervals.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/astro.lm2"

CalendarJulianDay:
    return: int
    run:
        double: base
        double: day
        double: fraction
        int: year
        int: month
        int: date
        Standard\assert(astro\eraCal2jd(2000 1 1 @base @day) = 0)
        Standard\assert(base + day = 2451544.5)
        Standard\assert(astro\eraJd2cal(base day @year @month @date @fraction) = 0)
        Standard\assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
        Standard\puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
        return: 0
```

The parts sum to 2451544.5; conversion back yields 2000-01-01 with a zero fraction of a day.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f257df4a71838d8e"></a>
## `eraCp`

VectorMatrix/CopyExtendExtract

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector to be copied |
| `c` | `@[]double` | [out] copy |

```c
void eraCp ( double p [ 3 ] , double c [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraCp`](../astro.lm2#L541):**

```lm2
astro\erfa\eraCp(input_p input_c)
```

**C implementation:** [cp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=en#line-3)

Source: [erfa.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-457) · [LMX adapter: astro.lm2:534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-534) · [erfa.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-458) · [LMX adapter: astro.lm2:534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-534) · [cp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=en#line-15) · [cp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a7bf4f302bc16f0"></a>
## `eraCpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [in] position/velocity vector to be copied |
| `c` | `@[][3]double` | [out] copy |

```c
void eraCpv ( double pv [ 2 ] [ 3 ] , double c [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraCpv`](../astro.lm2#L395):**

```lm2
astro\erfa\eraCpv(input_pv input_c)
```

**C implementation:** [cpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-3)

Source: [erfa.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-459) · [LMX adapter: astro.lm2:389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-389) · [cpv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-15) · [cpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c4ddeb7a8f5c811"></a>
## `eraCr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix to be copied |
| `c` | `@[][3]double` | [out] copy |

```c
void eraCr ( double r [ 3 ] [ 3 ] , double c [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraCr`](../astro.lm2#L451):**

```lm2
astro\erfa\eraCr(input_r input_c)
```

**C implementation:** [cr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-3)

Source: [erfa.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-460) · [LMX adapter: astro.lm2:445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-445) · [cr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-15) · [cr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_84563a7958ef2fa5"></a>
## `eraD2dtf`

Astronomy/Timescales

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `const: @char` | [in] time scale ID |
| `ndp` | `int` | [in] resolution |
| `d1` | `double` | [in] First part of time as a 2-part Julian Date; the date is `d1 + d2`. |
| `d2` | `double` | [in] Second part of time as a 2-part Julian Date; the date is `d1 + d2`. |
| `iy` | `@int` | [out] year in Gregorian calendar |
| `im` | `@int` | [out] month in Gregorian calendar |
| `id` | `@int` | [out] day in Gregorian calendar |
| `ihmsf` | `@[]int` | [out] hours, minutes, seconds, fraction |

**LMX result type:** `int`.

```c
int eraD2dtf ( const char * scale , int ndp , double d1 , double d2 , int * iy , int * im , int * id , int ihmsf [ 4 ] )
```

**Native result:** `int`.

**Call shape [`eraD2dtf`](../astro.lm2#L750):**

```lm2
astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
```

**C implementation:** [d2dtf.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-5)

Source: [erfa.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-390) · [LMX adapter: astro.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-730) · [erfa.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-391) · [LMX adapter: astro.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-730) · [d2dtf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-18) · [d2dtf.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-21) · [d2dtf.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-22) · [d2dtf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-17) · [d2dtf.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_cc8390b8546f6d6f"></a>
## `eraD2tf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] resolution |
| `days` | `double` | [in] interval in days |
| `sign` | `@char` | [out] '+' or '-' |
| `ihmsf` | `@[]int` | [out] hours, minutes, seconds, fraction |

```c
void eraD2tf ( int ndp , double days , char * sign , int ihmsf [ 4 ] )
```

**Native result:** `void`.

**Call shape [`eraD2tf`](../astro.lm2#L3685):**

```lm2
astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
```

**C implementation:** [d2tf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-4)

Source: [erfa.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-448) · [LMX adapter: astro.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3675) · [d2tf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-14) · [d2tf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-18) · [d2tf.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-13) · [d2tf.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-17)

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

**C implementation:** [dat.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-4)

Source: [erfa.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-393) · [LMX adapter: astro.lm2:3707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3707) · [dat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-51) · [dat.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-48) · [dat.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-47) · [dat.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-46) · [dat.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-45)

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

**C implementation:** [dtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-4)

Source: [erfa.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-394) · [LMX adapter: astro.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-137) · [dtdb.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-45) · [dtdb.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-47) · [dtdb.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-48) · [dtdb.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-46) · [dtdb.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14e353024bc3ffa7"></a>
## `eraDtf2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scale` | `const: @char` | [in] time scale ID |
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

**C implementation:** [dtf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-5)

Source: [erfa.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-396) · [LMX adapter: astro.lm2:755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-755) · [dtf2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-23) · [dtf2d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-18) · [dtf2d.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-19) · [dtf2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-17) · [dtf2d.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5795082fb0d9b156"></a>
## `eraEceq06`

Astronomy/EclipticCoordinates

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

**Native result:** `void`.

**Call shape [`eraEceq06`](../astro.lm2#L2593):**

```lm2
astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
```

**C implementation:** [eceq06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-3)

Source: [erfa.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-365) · [LMX adapter: astro.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2578) · [erfa.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-366) · [LMX adapter: astro.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2578) · [eceq06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-14) · [eceq06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-15) · [eceq06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a140c0a9261f6966"></a>
## `eraEcm06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian date; the date is `date1 + date2`. |
| `rm` | `@[][3]double` | [out] ICRS to ecliptic rotation matrix |

```c
void eraEcm06 ( double date1 , double date2 , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraEcm06`](../astro.lm2#L1502):**

```lm2
astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
```

**C implementation:** [ecm06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-3)

Source: [erfa.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-368) · [LMX adapter: astro.lm2:1494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1494) · [ecm06.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-12) · [ecm06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22796729158b9a98"></a>
## `eraEe00`

Astronomy/RotationAndTime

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

**Native result:** `double`.

**Call shape [`eraEe00`](../astro.lm2#L133):**

```lm2
astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
```

**C implementation:** [ee00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-3)

Source: [erfa.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-303) · [LMX adapter: astro.lm2:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-121) · [erfa.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-304) · [LMX adapter: astro.lm2:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-121) · [ee00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-13) · [ee00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-15) · [ee00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-14)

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

**C implementation:** [ee00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=en#line-3)

Source: [erfa.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-305) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [ee00a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=en#line-12)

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

**C implementation:** [ee00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=en#line-3)

Source: [erfa.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-306) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [ee00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=en#line-13)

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

**C implementation:** [ee06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=en#line-3)

Source: [erfa.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-307) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [ee06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=en#line-13)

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

**C implementation:** [eect00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=en#line-4)

Source: [erfa.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-308) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [eect00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0c754ba51202fdf5"></a>
## `eraEform`

Astronomy/GeodeticGeocentric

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

**Native result:** `int`.

**Call shape [`eraEform`](../astro.lm2#L3754):**

```lm2
astro\erfa\eraEform(input_n input_a input_f)
```

**C implementation:** [eform.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-4)

Source: [erfa.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-379) · [LMX adapter: astro.lm2:3744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3744) · [erfa.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-380) · [LMX adapter: astro.lm2:3744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3744) · [eform.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-16) · [eform.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-17) · [eform.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-13)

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

**C implementation:** [eo06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=en#line-3)

Source: [erfa.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-225) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [eo06a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c424759edced09b1"></a>
## `eraEors`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rnpb` | `@[][3]double` | [in] classical nutation x precession x bias matrix |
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

**C implementation:** [eors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-3)

Source: [erfa.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-226) · [LMX adapter: astro.lm2:861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-861) · [eors.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-13) · [eors.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-14)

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

<a id="worked-capi_cff463e139ba6d73"></a>
**LMX example · `eraEpb`**

Supply the Julian date of J2000.0 in two parts.

```lm2
double: day := 2451545.0
double: fraction := 0.0
double: measured := astro\erfa\eraEpb(day fraction)
```

To choose another instant in the same day, change only the fractional part.

**C implementation:** [epb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=en#line-4)

Source: [erfa.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-52) · [LMX adapter: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-179) · [epb.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=en#line-13)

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

**C implementation:** [epb2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-4)

Source: [erfa.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-53) · [LMX adapter: astro.lm2:3558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3558) · [epb2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-17) · [epb2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-16) · [epb2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-13)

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

<a id="worked-capi_2d019c8fcddcccef"></a>
**LMX example · `eraEpj`**

Convert Julian date 2451545.0 to a Julian epoch.

```lm2
JulianEpoch:
    return: double
    run:
        double: day := 2451545.0
        double: fraction := 0.0
        return: astro\erfa\eraEpj(day fraction)
```

The value 2000.0 identifies epoch J2000.0.

**C implementation:** [epj.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=en#line-4)

Source: [erfa.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-54) · [LMX adapter: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-179) · [epj.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=en#line-13)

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

**C implementation:** [epj2jd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-4)

Source: [erfa.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-55) · [LMX adapter: astro.lm2:3570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3570) · [epj2jd.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-17) · [epj2jd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-16) · [epj2jd.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a181ee2fab5178d3"></a>
## `eraEpv00`

Astronomy/Ephemerides

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `pvh` | `@[][3]double` | [out] heliocentric Earth position/velocity |
| `pvb` | `@[][3]double` | [out] barycentric Earth position/velocity |

**LMX result type:** `int`.

```c
int eraEpv00 ( double date1 , double date2 , double pvh [ 2 ] [ 3 ] , double pvb [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraEpv00`](../astro.lm2#L1315):**

```lm2
astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
```

<a id="worked-capi_a181ee2fab5178d3"></a>
**LMX example · `eraEpv00`**

Compare the result of `eraEpv00` with a reference value `expected` of the same type.

```lm2
int: observed := astro\erfa\eraEpv00(date1 date2 pvh pvb)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [epv00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-4)

Source: [erfa.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-172) · [LMX adapter: astro.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1303) · [erfa.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-173) · [LMX adapter: astro.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1303) · [epv00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-15) · [epv00.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-19) · [epv00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-18)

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

**C implementation:** [eqec06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-3)

Source: [erfa.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-369) · [LMX adapter: astro.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2597) · [eqec06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-15) · [eqec06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-19) · [eqec06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-16)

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

**C implementation:** [eqeq94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=en#line-4)

Source: [erfa.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-309) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [eqeq94.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=en#line-13)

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

**C implementation:** [era00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=en#line-4)

Source: [erfa.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-310) · [LMX adapter: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-179) · [era00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_22047e155dbb40be"></a>
## `eraFad03`

Astronomy/FundamentalArgs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `double` | [in] TDB, Julian centuries since J2000.0 |

**LMX result type:** `double`.

```c
double eraFad03 ( double t )
```

**Native result:** `double`.

**Call shape [`eraFad03`](../astro.lm2#L227):**

```lm2
astro\erfa\eraFad03(input_t)
```

<a id="worked-capi_22047e155dbb40be"></a>
**LMX example · `eraFad03`**

Measure how far the result of `eraFad03` lies from `reference`.

```lm2
double: observed := astro\erfa\eraFad03(t)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [fad03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=en#line-4)

Source: [erfa.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-178) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [erfa.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-179) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fad03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=en#line-14)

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

**C implementation:** [fae03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=en#line-4)

Source: [erfa.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-180) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fae03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=en#line-14)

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

**C implementation:** [faf03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=en#line-4)

Source: [erfa.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-181) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [faf03.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=en#line-15)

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

**C implementation:** [faju03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=en#line-4)

Source: [erfa.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-182) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [faju03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=en#line-14)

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

**C implementation:** [fal03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=en#line-4)

Source: [erfa.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-183) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fal03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=en#line-14)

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

**C implementation:** [falp03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=en#line-4)

Source: [erfa.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-184) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [falp03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=en#line-14)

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

**C implementation:** [fama03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=en#line-4)

Source: [erfa.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-185) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fama03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=en#line-14)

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

**C implementation:** [fame03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=en#line-4)

Source: [erfa.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-186) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fame03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=en#line-14)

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

**C implementation:** [fane03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=en#line-4)

Source: [erfa.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-187) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fane03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=en#line-14)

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

**C implementation:** [faom03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=en#line-4)

Source: [erfa.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-188) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [faom03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=en#line-14)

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

**C implementation:** [fapa03.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=en#line-3)

Source: [erfa.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-189) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fapa03.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=en#line-13)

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

**C implementation:** [fasa03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=en#line-4)

Source: [erfa.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-190) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fasa03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=en#line-14)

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

**C implementation:** [faur03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=en#line-4)

Source: [erfa.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-191) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [faur03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=en#line-14)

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

**C implementation:** [fave03.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=en#line-4)

Source: [erfa.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-192) · [LMX adapter: astro.lm2:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-221) · [fave03.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_80a86ba93eaa0b89"></a>
## `eraFk425`

Astronomy/StarCatalogs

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

**Native result:** `void`.

**Call shape [`eraFk425`](../astro.lm2#L2339):**

```lm2
astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
```

**C implementation:** [fk425.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-4)

Source: [erfa.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-328) · [LMX adapter: astro.lm2:2308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2308) · [erfa.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-329) · [LMX adapter: astro.lm2:2308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2308) · [fk425.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-21) · [fk425.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-27) · [fk425.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-22) · [fk425.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-28) · [fk425.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-23) · [fk425.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-29) · [fk425.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-24) · [fk425.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-30)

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

**C implementation:** [fk45z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-4)

Source: [erfa.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-335) · [LMX adapter: astro.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2845) · [fk45z.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-23) · [fk45z.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-22) · [fk45z.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-26)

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

**C implementation:** [fk524.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-4)

Source: [erfa.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-337) · [LMX adapter: astro.lm2:2343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2343) · [fk524.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-24) · [fk524.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-18) · [fk524.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-25) · [fk524.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-19) · [fk524.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-26) · [fk524.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-20) · [fk524.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-27) · [fk524.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-21)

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

**C implementation:** [fk52h.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-3)

Source: [erfa.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-343) · [LMX adapter: astro.lm2:2377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2377) · [fk52h.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-16) · [fk52h.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-18) · [fk52h.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-26) · [fk52h.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-24) · [fk52h.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-17) · [fk52h.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-25) · [fk52h.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-19) · [fk52h.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-27) · [fk52h.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-15) · [fk52h.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-23) · [fk52h.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-20) · [fk52h.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-28)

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

**C implementation:** [fk54z.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-3)

Source: [erfa.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-347) · [LMX adapter: astro.lm2:2998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2998) · [fk54z.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-16) · [fk54z.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-19) · [fk54z.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-15) · [fk54z.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e7131031ffefe61"></a>
## `eraFk5hip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r5h` | `@[][3]double` | [out] r-matrix: FK5 rotation wrt Hipparcos |
| `s5h` | `@[]double` | [out] r-vector: FK5 spin wrt Hipparcos |

```c
void eraFk5hip ( double r5h [ 3 ] [ 3 ] , double s5h [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraFk5hip`](../astro.lm2#L904):**

```lm2
astro\erfa\eraFk5hip(input_r5h input_s5h)
```

<a id="worked-capi_8e7131031ffefe61"></a>
**LMX example · `eraFk5hip`**

Count calls to `eraFk5hip` while processing the next item.

```lm2
if: hasItem
    astro\erfa\eraFk5hip(r5h s5h)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [fk5hip.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-4)

Source: [erfa.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-350) · [LMX adapter: astro.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-898) · [fk5hip.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-13) · [fk5hip.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-14)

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

**C implementation:** [fk5hz.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-4)

Source: [erfa.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-351) · [LMX adapter: astro.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2651) · [fk5hz.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-16) · [fk5hz.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-17) · [fk5hz.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-21) · [fk5hz.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-15) · [fk5hz.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-20)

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
| `r` | `@[][3]double` | [out] rotation matrix |

```c
void eraFw2m ( double gamb , double phib , double psi , double eps , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraFw2m`](../astro.lm2#L1769):**

```lm2
astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
```

**C implementation:** [fw2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-3)

Source: [erfa.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-227) · [LMX adapter: astro.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1757) · [fw2m.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-16) · [fw2m.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-13) · [fw2m.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-14) · [fw2m.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-15) · [fw2m.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-19)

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

**C implementation:** [fw2xy.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-3)

Source: [erfa.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-229) · [LMX adapter: astro.lm2:2615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2615) · [fw2xy.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-16) · [fw2xy.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-13) · [fw2xy.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-14) · [fw2xy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-15) · [fw2xy.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8a89ac616fdf1860"></a>
## `eraG2icrs`

Astronomy/GalacticCoordinates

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

**Native result:** `void`.

**Call shape [`eraG2icrs`](../astro.lm2#L3114):**

```lm2
astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
```

**C implementation:** [g2icrs.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-4)

Source: [erfa.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-375) · [LMX adapter: astro.lm2:3103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3103) · [erfa.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-376) · [LMX adapter: astro.lm2:3103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3103) · [g2icrs.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-14) · [g2icrs.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-18) · [g2icrs.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-13) · [g2icrs.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9319bd88f71867a4"></a>
## `eraGc2gd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] ellipsoid identifier |
| `xyz` | `@[]double` | [in] geocentric vector |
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

**C implementation:** [gc2gd.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-4)

Source: [erfa.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-381) · [LMX adapter: astro.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3594) · [gc2gd.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-19) · [gc2gd.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-21) · [gc2gd.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-15) · [gc2gd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-20) · [gc2gd.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_38e80c6131081f35"></a>
## `eraGc2gde`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] equatorial radius |
| `f` | `double` | [in] flattening |
| `xyz` | `@[]double` | [in] geocentric vector |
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

**C implementation:** [gc2gde.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-4)

Source: [erfa.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-383) · [LMX adapter: astro.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1663) · [gc2gde.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-15) · [gc2gde.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-20) · [gc2gde.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-16) · [gc2gde.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-22) · [gc2gde.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-21) · [gc2gde.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-17)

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
| `xyz` | `@[]double` | [out] geocentric vector |

**LMX result type:** `int`.

```c
int eraGd2gc ( int n , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraGd2gc`](../astro.lm2#L3625):**

```lm2
astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
```

**C implementation:** [gd2gc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-4)

Source: [erfa.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-385) · [LMX adapter: astro.lm2:3612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3612) · [gd2gc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-16) · [gd2gc.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-18) · [gd2gc.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-15) · [gd2gc.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-17) · [gd2gc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-21)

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
| `xyz` | `@[]double` | [out] geocentric vector |

**LMX result type:** `int`.

```c
int eraGd2gce ( double a , double f , double elong , double phi , double height , double xyz [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraGd2gce`](../astro.lm2#L1806):**

```lm2
astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
```

**C implementation:** [gd2gce.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-4)

Source: [erfa.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-387) · [LMX adapter: astro.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1791) · [gd2gce.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-15) · [gd2gce.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-17) · [gd2gce.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-16) · [gd2gce.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-19) · [gd2gce.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-18) · [gd2gce.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-22)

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

**C implementation:** [erfadatextra.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-25)

Source: [erfaextra.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-74) · [LMX adapter: astro.lm2:3821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3821) · [erfadatextra.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-30)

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

**C implementation:** [gmst00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-4)

Source: [erfa.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-311) · [LMX adapter: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-313) · [gmst00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-15) · [gmst00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-14)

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

**C implementation:** [gmst06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-4)

Source: [erfa.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-312) · [LMX adapter: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-313) · [gmst06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-14) · [gmst06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-13)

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

**C implementation:** [gmst82.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=en#line-4)

Source: [erfa.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-313) · [LMX adapter: astro.lm2:179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-179) · [gmst82.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=en#line-13)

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

**C implementation:** [gst00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-3)

Source: [erfa.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-314) · [LMX adapter: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-313) · [gst00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-14) · [gst00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-13)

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

**C implementation:** [gst00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=en#line-3)

Source: [erfa.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-315) · [LMX adapter: astro.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-296) · [gst00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=en#line-13)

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
| `rnpb` | `@[][3]double` | [in] nutation x precession x bias matrix |

**LMX result type:** `double`.

```c
double eraGst06 ( double uta , double utb , double tta , double ttb , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraGst06`](../astro.lm2#L1786):**

```lm2
astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
```

**C implementation:** [gst06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-3)

Source: [erfa.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-316) · [LMX adapter: astro.lm2:1773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1773) · [gst06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-15) · [gst06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-14) · [gst06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-13)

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

**C implementation:** [gst06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-3)

Source: [erfa.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-318) · [LMX adapter: astro.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-313) · [gst06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-14) · [gst06a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-13)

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

**C implementation:** [gst94.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=en#line-3)

Source: [erfa.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-319) · [LMX adapter: astro.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-296) · [gst94.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=en#line-13)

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

**C implementation:** [h2fk5.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-3)

Source: [erfa.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-353) · [LMX adapter: astro.lm2:2407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2407) · [h2fk5.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-24) · [h2fk5.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-26) · [h2fk5.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-18) · [h2fk5.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-16) · [h2fk5.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-25) · [h2fk5.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-17) · [h2fk5.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-27) · [h2fk5.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-19) · [h2fk5.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-23) · [h2fk5.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-15) · [h2fk5.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-28) · [h2fk5.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-20)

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

**C implementation:** [hd2ae.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-4)

Source: [erfa.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-426) · [LMX adapter: astro.lm2:2829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2829) · [hd2ae.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-20) · [hd2ae.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-16) · [hd2ae.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-21) · [hd2ae.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-15) · [hd2ae.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-17)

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

**C implementation:** [hd2pa.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-3)

Source: [erfa.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-428) · [LMX adapter: astro.lm2:208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-208) · [hd2pa.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-13) · [hd2pa.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-12) · [hd2pa.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-14)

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

**C implementation:** [hfk5z.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-4)

Source: [erfa.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-357) · [LMX adapter: astro.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2729) · [hfk5z.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-21) · [hfk5z.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-17) · [hfk5z.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-23) · [hfk5z.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-16) · [hfk5z.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-22) · [hfk5z.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-20) · [hfk5z.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-15)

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

**C implementation:** [icrs2g.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-3)

Source: [erfa.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-377) · [LMX adapter: astro.lm2:3118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3118) · [icrs2g.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-17) · [icrs2g.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-13) · [icrs2g.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-16) · [icrs2g.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7448f064615586d6"></a>
## `eraIr`

VectorMatrix/Initialization

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [out] r-matrix |

```c
void eraIr ( double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraIr`](../astro.lm2#L436):**

```lm2
astro\erfa\eraIr(input_r)
```

**C implementation:** [ir.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=en#line-3)

Source: [erfa.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-464) · [LMX adapter: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-431) · [erfa.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-465) · [LMX adapter: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-431) · [ir.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=en#line-12)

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

**C implementation:** [jd2cal.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-5)

Source: [erfa.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-56) · [LMX adapter: astro.lm2:3538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3538) · [jd2cal.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-15) · [jd2cal.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-21) · [jd2cal.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-20) · [jd2cal.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-19) · [jd2cal.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9ddad21dc7040360"></a>
## `eraJdcalf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndp` | `int` | [in] number of decimal places of days in fraction |
| `dj1` | `double` | [in] dj1+dj2 = Julian Date (argument 1 of the source group `dj1, dj2`). |
| `dj2` | `double` | [in] dj1+dj2 = Julian Date (argument 2 of the source group `dj1, dj2`). |
| `iymdf` | `@[]int` | [out] year, month, day, fraction in Gregorian calendar |

**LMX result type:** `int`.

```c
int eraJdcalf ( int ndp , double dj1 , double dj2 , int iymdf [ 4 ] )
```

**Native result:** `int`.

**Call shape [`eraJdcalf`](../astro.lm2#L3641):**

```lm2
astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
```

**C implementation:** [jdcalf.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-4)

Source: [erfa.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-58) · [LMX adapter: astro.lm2:3630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3630) · [jdcalf.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-15) · [jdcalf.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-18) · [jdcalf.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e5e07e6896ff9648"></a>
## `eraLd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bm` | `double` | [in] mass of the gravitating body (solar masses) |
| `p` | `@[]double` | [in] direction from observer to source (unit vector) |
| `q` | `@[]double` | [in] direction from body to source (unit vector) |
| `e` | `@[]double` | [in] direction from body to observer (unit vector) |
| `em` | `double` | [in] distance from body to observer (au) |
| `dlim` | `double` | [in] deflection limiter |
| `p1` | `@[]double` | [out] observer to deflected source (unit vector) |

```c
void eraLd ( double bm , double p [ 3 ] , double q [ 3 ] , double e [ 3 ] , double em , double dlim , double p1 [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLd`](../astro.lm2#L1266):**

```lm2
astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
```

**C implementation:** [ld.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-4)

Source: [erfa.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-154) · [LMX adapter: astro.lm2:1250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1250) · [ld.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-15) · [ld.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-20) · [ld.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-18) · [ld.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-19) · [ld.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-16) · [ld.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-23) · [ld.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_60fe4944af12c910"></a>
## `eraLdn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] number of bodies |
| `b` | `@[]eraLDBODY` | [in] data for each of the n bodies: |
| `ob` | `@[]double` | [in] barycentric position of the observer (au) |
| `sc` | `@[]double` | [in] observer to star coord direction (unit vector) |
| `sn` | `@[]double` | [out] observer to deflected star (unit vector) |

```c
void eraLdn ( int n , eraLDBODY b [ ] , double ob [ 3 ] , double sc [ 3 ] , double sn [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLdn`](../astro.lm2#L3702):**

```lm2
astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
```

**C implementation:** [ldn.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-4)

Source: [erfa.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-156) · [LMX adapter: astro.lm2:3690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3690) · [ldn.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-16) · [ldn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-15) · [ldn.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-20) · [ldn.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-21) · [ldn.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_10be2e4f54b9597d"></a>
## `eraLdsun`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] direction from observer to star (unit vector) |
| `e` | `@[]double` | [in] direction from Sun to observer (unit vector) |
| `em` | `double` | [in] distance from Sun to observer (au) |
| `p1` | `@[]double` | [out] observer to deflected star (unit vector) |

```c
void eraLdsun ( double p [ 3 ] , double e [ 3 ] , double em , double p1 [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLdsun`](../astro.lm2#L1038):**

```lm2
astro\erfa\eraLdsun(input_p input_e input_em input_p1)
```

**C implementation:** [ldsun.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-3)

Source: [erfa.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-158) · [LMX adapter: astro.lm2:1028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1028) · [ldsun.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-13) · [ldsun.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-14) · [ldsun.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-12) · [ldsun.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-17)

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

**C implementation:** [lteceq.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-3)

Source: [erfa.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-371) · [LMX adapter: astro.lm2:2797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2797) · [lteceq.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-14) · [lteceq.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-17) · [lteceq.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b0646f3beb0ed6da"></a>
## `eraLtecm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rm` | `@[][3]double` | [out] ICRS to ecliptic rotation matrix |

```c
void eraLtecm ( double epj , double rm [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtecm`](../astro.lm2#L1160):**

```lm2
astro\erfa\eraLtecm(input_epj input_rm)
```

**C implementation:** [ltecm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-4)

Source: [erfa.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-372) · [LMX adapter: astro.lm2:1154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1154) · [ltecm.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-13) · [ltecm.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-16)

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

**C implementation:** [lteqec.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-3)

Source: [erfa.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-373) · [LMX adapter: astro.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2813) · [lteqec.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-17) · [lteqec.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-14) · [lteqec.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b7f2f61b98cebd22"></a>
## `eraLtp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rp` | `@[][3]double` | [out] precession matrix, J2000.0 to date |

```c
void eraLtp ( double epj , double rp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtp`](../astro.lm2#L1170):**

```lm2
astro\erfa\eraLtp(input_epj input_rp)
```

**C implementation:** [ltp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-3)

Source: [erfa.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-231) · [LMX adapter: astro.lm2:1164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1164) · [ltp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-12) · [ltp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_8e021044852681f3"></a>
## `eraLtpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `rpb` | `@[][3]double` | [out] precession+bias matrix, J2000.0 to date |

```c
void eraLtpb ( double epj , double rpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpb`](../astro.lm2#L1180):**

```lm2
astro\erfa\eraLtpb(input_epj input_rpb)
```

**C implementation:** [ltpb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-4)

Source: [erfa.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-232) · [LMX adapter: astro.lm2:1174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1174) · [ltpb.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-13) · [ltpb.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d686904272bfb00e"></a>
## `eraLtpecl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `vec` | `@[]double` | [out] ecliptic pole unit vector |

```c
void eraLtpecl ( double epj , double vec [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpecl`](../astro.lm2#L1222):**

```lm2
astro\erfa\eraLtpecl(input_epj input_vec)
```

**C implementation:** [ltpecl.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-4)

Source: [erfa.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-233) · [LMX adapter: astro.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1216) · [ltpecl.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-13) · [ltpecl.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c98496e6d1d2fc6d"></a>
## `eraLtpequ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epj` | `double` | [in] Julian epoch (TT) |
| `veq` | `@[]double` | [out] equator pole unit vector |

```c
void eraLtpequ ( double epj , double veq [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraLtpequ`](../astro.lm2#L1232):**

```lm2
astro\erfa\eraLtpequ(input_epj input_veq)
```

**C implementation:** [ltpequ.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-4)

Source: [erfa.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-234) · [LMX adapter: astro.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1226) · [ltpequ.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-13) · [ltpequ.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_efc8851b3578c9d6"></a>
## `eraMoon98`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TT date part A |
| `date2` | `double` | [in] TT date part B |
| `pv` | `@[][3]double` | [out] Moon p,v, GCRS (au, au/d, Note 5) |

```c
void eraMoon98 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraMoon98`](../astro.lm2#L1279):**

```lm2
astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
```

**C implementation:** [moon98.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-5)

Source: [erfa.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-175) · [LMX adapter: astro.lm2:1271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1271) · [moon98.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-16) · [moon98.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-17) · [moon98.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_04dbe3231e82a72c"></a>
## `eraNum00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `@[][3]double` | [out] nutation matrix |

```c
void eraNum00a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum00a`](../astro.lm2#L1514):**

```lm2
astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
```

**C implementation:** [num00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-3)

Source: [erfa.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-235) · [LMX adapter: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1506) · [num00a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-12) · [num00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46e1a617821dc77c"></a>
## `eraNum00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `@[][3]double` | [out] nutation matrix |

```c
void eraNum00b ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum00b`](../astro.lm2#L1521):**

```lm2
astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
```

**C implementation:** [num00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-3)

Source: [erfa.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-236) · [LMX adapter: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1506) · [num00b.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-12) · [num00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7fb9df4aa33a644a"></a>
## `eraNum06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatn` | `@[][3]double` | [out] nutation matrix |

```c
void eraNum06a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNum06a`](../astro.lm2#L1528):**

```lm2
astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
```

**C implementation:** [num06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-3)

Source: [erfa.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-237) · [LMX adapter: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1506) · [num06a.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-12) · [num06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f7e99c4c45207030"></a>
## `eraNumat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epsa` | `double` | [in] mean obliquity of date |
| `dpsi` | `double` | [in] nutation (argument 1 of the source group `dpsi, deps`). |
| `deps` | `double` | [in] nutation (argument 2 of the source group `dpsi, deps`). |
| `rmatn` | `@[][3]double` | [out] nutation matrix |

```c
void eraNumat ( double epsa , double dpsi , double deps , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNumat`](../astro.lm2#L1693):**

```lm2
astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
```

**C implementation:** [numat.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-3)

Source: [erfa.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-238) · [LMX adapter: astro.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1683) · [numat.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-13) · [numat.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-12) · [numat.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-16)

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

**C implementation:** [nut00a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-4)

Source: [erfa.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-239) · [LMX adapter: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3037) · [nut00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-14) · [nut00a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-17)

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

**C implementation:** [nut00b.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-4)

Source: [erfa.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-240) · [LMX adapter: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3037) · [nut00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-13) · [nut00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-16)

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

**C implementation:** [nut06a.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-4)

Source: [erfa.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-241) · [LMX adapter: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3037) · [nut06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-14) · [nut06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-17)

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

**C implementation:** [nut80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-4)

Source: [erfa.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-242) · [LMX adapter: astro.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3037) · [nut80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-13) · [nut80.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-17) · [nut80.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bcd9d64dcb182e0b"></a>
## `eraNutm80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] TDB date (argument 2 of the source group `date1, date2`). |
| `rmatn` | `@[][3]double` | [out] nutation matrix |

```c
void eraNutm80 ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraNutm80`](../astro.lm2#L1535):**

```lm2
astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
```

**C implementation:** [nutm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-3)

Source: [erfa.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-243) · [LMX adapter: astro.lm2:1506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1506) · [nutm80.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-12) · [nutm80.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-15)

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

**C implementation:** [obl06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=en#line-4)

Source: [erfa.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-244) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [obl06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=en#line-13)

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

**C implementation:** [obl80.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=en#line-4)

Source: [erfa.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-245) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [obl80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=en#line-13)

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

**C implementation:** [p06e.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-4)

Source: [erfa.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-246) · [LMX adapter: astro.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3378) · [p06e.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-24) · [p06e.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-27) · [p06e.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-25) · [p06e.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-29) · [p06e.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-18) · [p06e.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-21) · [p06e.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-28) · [p06e.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-34) · [p06e.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-23) · [p06e.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-33) · [p06e.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-35) · [p06e.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-26) · [p06e.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-36) · [p06e.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-22) · [p06e.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-32) · [p06e.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-30) · [p06e.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_03f0bbbee1018129"></a>
## `eraP2pv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector |
| `pv` | `@[][3]double` | [out] pv-vector |

```c
void eraP2pv ( double p [ 3 ] , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraP2pv`](../astro.lm2#L994):**

```lm2
astro\erfa\eraP2pv(input_p input_pv)
```

**C implementation:** [p2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-3)

Source: [erfa.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-461) · [LMX adapter: astro.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-988) · [p2pv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-12) · [p2pv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fddd09db243795cd"></a>
## `eraP2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector |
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

**C implementation:** [p2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-3)

Source: [erfa.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-492) · [LMX adapter: astro.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1101) · [p2s.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-12) · [p2s.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-16) · [p2s.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-17) · [p2s.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a0caf67b36370b1e"></a>
## `eraPap`

VectorMatrix/SeparationAndAngle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] direction of reference point |
| `b` | `@[]double` | [in] direction of point whose PA is required |

**LMX result type:** `double`.

```c
double eraPap ( double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraPap`](../astro.lm2#L500):**

```lm2
astro\erfa\eraPap(input_a input_b)
```

**C implementation:** [pap.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=en#line-3)

Source: [erfa.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-484) · [LMX adapter: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-492) · [erfa.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-485) · [LMX adapter: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-492) · [pap.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=en#line-12) · [pap.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=en#line-13)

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

**C implementation:** [pas.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-3)

Source: [erfa.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-486) · [LMX adapter: astro.lm2:21](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-21) · [pas.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-12) · [pas.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-13) · [pas.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-14) · [pas.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-15)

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

**C implementation:** [pb06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-3)

Source: [erfa.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-252) · [LMX adapter: astro.lm2:3253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3253) · [pb06.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-20) · [pb06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-19) · [pb06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-18) · [pb06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_46012da0a9b23792"></a>
## `eraPdp`

VectorMatrix/VectorOps

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector |
| `b` | `@[]double` | [in] second p-vector |

**LMX result type:** `double`.

```c
double eraPdp ( double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraPdp`](../astro.lm2#L507):**

```lm2
astro\erfa\eraPdp(input_a input_b)
```

**C implementation:** [pdp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=en#line-3)

Source: [erfa.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-502) · [LMX adapter: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-492) · [erfa.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-503) · [LMX adapter: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-492) · [pdp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=en#line-12) · [pdp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=en#line-13)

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

**C implementation:** [pfw06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-4)

Source: [erfa.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-254) · [LMX adapter: astro.lm2:3359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3359) · [pfw06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-14) · [pfw06.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-20) · [pfw06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-17) · [pfw06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-18) · [pfw06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2e4a79ca59c0ab83"></a>
## `eraPlan94`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] TDB date part A |
| `date2` | `double` | [in] TDB date part B |
| `np` | `int` | [in] planet (1=Mercury, 2=Venus, 3=EMB, 4=Mars, 5=Jupiter, 6=Saturn, 7=Uranus, 8=Neptune) |
| `pv` | `@[][3]double` | [out] planet p,v (heliocentric, J2000.0, au,au/d) |

**LMX result type:** `int`.

```c
int eraPlan94 ( double date1 , double date2 , int np , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraPlan94`](../astro.lm2#L3032):**

```lm2
astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
```

**C implementation:** [plan94.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-4)

Source: [erfa.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-176) · [LMX adapter: astro.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3021) · [plan94.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-17) · [plan94.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-18) · [plan94.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-19) · [plan94.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1211587f2ddd1f98"></a>
## `eraPm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector |

**LMX result type:** `double`.

```c
double eraPm ( double p [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraPm`](../astro.lm2#L522):**

```lm2
astro\erfa\eraPm(input_p)
```

**C implementation:** [pm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=en#line-3)

Source: [erfa.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-504) · [LMX adapter: astro.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-517) · [pm.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_725fd345760f7b12"></a>
## `eraPmat00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |

```c
void eraPmat00 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat00`](../astro.lm2#L1438):**

```lm2
astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
```

**C implementation:** [pmat00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-3)

Source: [erfa.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-256) · [LMX adapter: astro.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1430) · [pmat00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-13) · [pmat00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e13128b09ebee9e1"></a>
## `eraPmat06`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |

```c
void eraPmat06 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat06`](../astro.lm2#L1445):**

```lm2
astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
```

**C implementation:** [pmat06.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-3)

Source: [erfa.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-257) · [LMX adapter: astro.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1430) · [pmat06.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-13) · [pmat06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_431601e72cc80bd3"></a>
## `eraPmat76`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] ending date, TT (argument 1 of the source group `date1, date2`). |
| `date2` | `double` | [in] ending date, TT (argument 2 of the source group `date1, date2`). |
| `rmatp` | `@[][3]double` | [out] precession matrix, J2000.0 -> date1+date2 |

```c
void eraPmat76 ( double date1 , double date2 , double rmatp [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmat76`](../astro.lm2#L1547):**

```lm2
astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
```

**C implementation:** [pmat76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-4)

Source: [erfa.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-258) · [LMX adapter: astro.lm2:1539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1539) · [pmat76.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-13) · [pmat76.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_89c0a274ef433bf9"></a>
## `eraPmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector |
| `b` | `@[]double` | [in] second p-vector |
| `amb` | `@[]double` | [out] a - b |

```c
void eraPmp ( double a [ 3 ] , double b [ 3 ] , double amb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmp`](../astro.lm2#L464):**

```lm2
astro\erfa\eraPmp(input_a input_b input_amb)
```

**C implementation:** [pmp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-3)

Source: [erfa.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-505) · [LMX adapter: astro.lm2:456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-456) · [pmp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-12) · [pmp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-16) · [pmp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-13)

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
| `pob` | `@[]double` | [in] SSB to observer vector (au) |
| `pco` | `@[]double` | [out] coordinate direction (BCRS unit vector) |

```c
void eraPmpx ( double rc , double dc , double pr , double pd , double px , double rv , double pmt , double pob [ 3 ] , double pco [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPmpx`](../astro.lm2#L1939):**

```lm2
astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
```

**C implementation:** [pmpx.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-4)

Source: [erfa.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-159) · [LMX adapter: astro.lm2:1919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1919) · [pmpx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-15) · [pmpx.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-24) · [pmpx.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-17) · [pmpx.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-20) · [pmpx.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-21) · [pmpx.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-16) · [pmpx.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-18) · [pmpx.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-19)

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

**C implementation:** [pmsafe.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-3)

Source: [erfa.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-162) · [LMX adapter: astro.lm2:1993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1993) · [pmsafe.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-18) · [pmsafe.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-30) · [pmsafe.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-23) · [pmsafe.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-24) · [pmsafe.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-25) · [pmsafe.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-26) · [pmsafe.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-20) · [pmsafe.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-32) · [pmsafe.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-19) · [pmsafe.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-31) · [pmsafe.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-21) · [pmsafe.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-33) · [pmsafe.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-17) · [pmsafe.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-29) · [pmsafe.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-22) · [pmsafe.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_58a213635e1f3c33"></a>
## `eraPn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [in] p-vector |
| `r` | `@double` | [out] modulus |
| `u` | `@[]double` | [out] unit vector |

```c
void eraPn ( double p [ 3 ] , double * r , double u [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn`](../astro.lm2#L1082):**

```lm2
astro\erfa\eraPn(input_p input_r input_u)
```

**C implementation:** [pn.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-3)

Source: [erfa.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-506) · [LMX adapter: astro.lm2:1074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1074) · [pn.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-12) · [pn.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-15) · [pn.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-16)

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
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |
| `rn` | `@[][3]double` | [out] nutation matrix |
| `rbpn` | `@[][3]double` | [out] GCRS-to-true matrix |

```c
void eraPn00 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00`](../astro.lm2#L2538):**

```lm2
astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**C implementation:** [pn00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-3)

Source: [erfa.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-259) · [LMX adapter: astro.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2516) · [pn00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-17) · [pn00.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-18) · [pn00.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-21) · [pn00.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-22) · [pn00.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-24) · [pn00.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-26) · [pn00.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-25) · [pn00.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-23)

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
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |
| `rn` | `@[][3]double` | [out] nutation matrix |
| `rbpn` | `@[][3]double` | [out] GCRS-to-true matrix |

```c
void eraPn00a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00a`](../astro.lm2#L3326):**

```lm2
astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**C implementation:** [pn00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-3)

Source: [erfa.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-263) · [LMX adapter: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3304) · [pn00a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-17) · [pn00a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-20) · [pn00a.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-21) · [pn00a.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-22) · [pn00a.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-24) · [pn00a.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-26) · [pn00a.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-25) · [pn00a.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-23)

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
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |
| `rn` | `@[][3]double` | [out] nutation matrix |
| `rbpn` | `@[][3]double` | [out] GCRS-to-true matrix |

```c
void eraPn00b ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn00b`](../astro.lm2#L3340):**

```lm2
astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**C implementation:** [pn00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-3)

Source: [erfa.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-267) · [LMX adapter: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3304) · [pn00b.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-17) · [pn00b.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-20) · [pn00b.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-21) · [pn00b.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-22) · [pn00b.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-24) · [pn00b.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-26) · [pn00b.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-25) · [pn00b.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-23)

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
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |
| `rn` | `@[][3]double` | [out] nutation matrix |
| `rbpn` | `@[][3]double` | [out] GCRS-to-true matrix |

```c
void eraPn06 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn06`](../astro.lm2#L2552):**

```lm2
astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**C implementation:** [pn06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-4)

Source: [erfa.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-271) · [LMX adapter: astro.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2516) · [pn06.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-18) · [pn06.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-19) · [pn06.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-22) · [pn06.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-23) · [pn06.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-25) · [pn06.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-27) · [pn06.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-26) · [pn06.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-24)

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
| `rb` | `@[][3]double` | [out] frame bias matrix |
| `rp` | `@[][3]double` | [out] precession matrix |
| `rbp` | `@[][3]double` | [out] bias-precession matrix |
| `rn` | `@[][3]double` | [out] nutation matrix |
| `rbpn` | `@[][3]double` | [out] GCRS-to-true matrix |

```c
void eraPn06a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPn06a`](../astro.lm2#L3354):**

```lm2
astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
```

**C implementation:** [pn06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-3)

Source: [erfa.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-275) · [LMX adapter: astro.lm2:3304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3304) · [pn06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-17) · [pn06a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-20) · [pn06a.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-21) · [pn06a.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-22) · [pn06a.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-24) · [pn06a.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-26) · [pn06a.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-25) · [pn06a.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3a564a5b0ac52a3a"></a>
## `eraPnm00a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `@[][3]double` | [out] bias-precession-nutation matrix |

```c
void eraPnm00a ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm00a`](../astro.lm2#L1457):**

```lm2
astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
```

**C implementation:** [pnm00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-3)

Source: [erfa.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-279) · [LMX adapter: astro.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1449) · [pnm00a.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-13) · [pnm00a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_c3b1c88c57b0326e"></a>
## `eraPnm00b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rbpn` | `@[][3]double` | [out] bias-precession-nutation matrix |

```c
void eraPnm00b ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm00b`](../astro.lm2#L1464):**

```lm2
astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
```

**C implementation:** [pnm00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-3)

Source: [erfa.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-280) · [LMX adapter: astro.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1449) · [pnm00b.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-13) · [pnm00b.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_467676fb91f33166"></a>
## `eraPnm06a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rnpb` | `@[][3]double` | [out] bias-precession-nutation matrix |

```c
void eraPnm06a ( double date1 , double date2 , double rnpb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm06a`](../astro.lm2#L1571):**

```lm2
astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
```

**C implementation:** [pnm06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-3)

Source: [erfa.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-281) · [LMX adapter: astro.lm2:1563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1563) · [pnm06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-14) · [pnm06a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_bb18df9a705af6c8"></a>
## `eraPnm80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date1` | `double` | [in] First part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `date2` | `double` | [in] Second part of TT as a 2-part Julian Date; the date is `date1 + date2`. |
| `rmatpn` | `@[][3]double` | [out] combined precession/nutation matrix |

```c
void eraPnm80 ( double date1 , double date2 , double rmatpn [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPnm80`](../astro.lm2#L1559):**

```lm2
astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
```

**C implementation:** [pnm80.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-3)

Source: [erfa.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-282) · [LMX adapter: astro.lm2:1551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1551) · [pnm80.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-13) · [pnm80.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_630ad5a4c70b413d"></a>
## `eraPom00`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xp` | `double` | [in] coordinates of the pole (radians, Note 1) (argument 1 of the source group `xp, yp`). |
| `yp` | `double` | [in] coordinates of the pole (radians, Note 1) (argument 2 of the source group `xp, yp`). |
| `sp` | `double` | [in] the TIO locator s' (radians, Note 2) |
| `rpom` | `@[][3]double` | [out] polar-motion matrix |

```c
void eraPom00 ( double xp , double yp , double sp , double rpom [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPom00`](../astro.lm2#L1721):**

```lm2
astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
```

**C implementation:** [pom00.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-3)

Source: [erfa.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-283) · [LMX adapter: astro.lm2:1711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1711) · [pom00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-16) · [pom00.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-13) · [pom00.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5aea49dd05f0f6a2"></a>
## `eraPpp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector |
| `b` | `@[]double` | [in] second p-vector |
| `apb` | `@[]double` | [out] a + b |

```c
void eraPpp ( double a [ 3 ] , double b [ 3 ] , double apb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPpp`](../astro.lm2#L476):**

```lm2
astro\erfa\eraPpp(input_a input_b input_apb)
```

**C implementation:** [ppp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-3)

Source: [erfa.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-507) · [LMX adapter: astro.lm2:468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-468) · [ppp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-12) · [ppp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-16) · [ppp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_14a5de8fcc65b38e"></a>
## `eraPpsp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector |
| `s` | `double` | [in] scalar (multiplier for b) |
| `b` | `@[]double` | [in] second p-vector |
| `apsb` | `@[]double` | [out] a + s*b |

```c
void eraPpsp ( double a [ 3 ] , double s , double b [ 3 ] , double apsb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPpsp`](../astro.lm2#L1069):**

```lm2
astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
```

**C implementation:** [ppsp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-3)

Source: [erfa.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-508) · [LMX adapter: astro.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1059) · [ppsp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-12) · [ppsp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-17) · [ppsp.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-14) · [ppsp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-13)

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

**C implementation:** [pr00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-4)

Source: [erfa.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-284) · [LMX adapter: astro.lm2:3075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3075) · [pr00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-14) · [pr00.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-17)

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

**C implementation:** [prec76.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-4)

Source: [erfa.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-286) · [LMX adapter: astro.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2688) · [prec76.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-18) · [prec76.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-19) · [prec76.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-24) · [prec76.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-23) · [prec76.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ccea65c4d349e75f"></a>
## `eraPv2p`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [in] pv-vector |
| `p` | `@[]double` | [out] p-vector |

```c
void eraPv2p ( double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPv2p`](../astro.lm2#L800):**

```lm2
astro\erfa\eraPv2p(input_pv input_p)
```

**C implementation:** [pv2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-3)

Source: [erfa.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-462) · [LMX adapter: astro.lm2:794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-794) · [pv2p.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-15) · [pv2p.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_72c52fa57a85e345"></a>
## `eraPv2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [in] pv-vector |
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

**C implementation:** [pv2s.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-3)

Source: [erfa.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-493) · [LMX adapter: astro.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-840) · [pv2s.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-21) · [pv2s.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-18) · [pv2s.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-14) · [pv2s.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-19) · [pv2s.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-22) · [pv2s.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-20) · [pv2s.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_924e83b3e06c27a0"></a>
## `eraPvdpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[][3]double` | [in] first pv-vector |
| `b` | `@[][3]double` | [in] second pv-vector |
| `adb` | `@[]double` | [out] a . b (see note) |

```c
void eraPvdpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double adb [ 2 ] )
```

**Native result:** `void`.

**Call shape [`eraPvdpv`](../astro.lm2#L789):**

```lm2
astro\erfa\eraPvdpv(input_a input_b input_adb)
```

**C implementation:** [pvdpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-3)

Source: [erfa.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-509) · [LMX adapter: astro.lm2:781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-781) · [pvdpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-12) · [pvdpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-16) · [pvdpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_f30f3d104f504308"></a>
## `eraPvm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [in] pv-vector |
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

**C implementation:** [pvm.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-3)

Source: [erfa.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-510) · [LMX adapter: astro.lm2:805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-805) · [pvm.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-12) · [pvm.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-15) · [pvm.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1650c429e91e1fce"></a>
## `eraPvmpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[][3]double` | [in] first pv-vector |
| `b` | `@[][3]double` | [in] second pv-vector |
| `amb` | `@[][3]double` | [out] a - b |

```c
void eraPvmpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double amb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvmpv`](../astro.lm2#L361):**

```lm2
astro\erfa\eraPvmpv(input_a input_b input_amb)
```

**C implementation:** [pvmpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-3)

Source: [erfa.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-511) · [LMX adapter: astro.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-353) · [pvmpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-12) · [pvmpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-16) · [pvmpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fc091eb467fb53e6"></a>
## `eraPvppv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[][3]double` | [in] first pv-vector |
| `b` | `@[][3]double` | [in] second pv-vector |
| `apb` | `@[][3]double` | [out] a + b |

```c
void eraPvppv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double apb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvppv`](../astro.lm2#L373):**

```lm2
astro\erfa\eraPvppv(input_a input_b input_apb)
```

**C implementation:** [pvppv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-3)

Source: [erfa.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-512) · [LMX adapter: astro.lm2:365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-365) · [pvppv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-12) · [pvppv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-16) · [pvppv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_247e308844c15175"></a>
## `eraPvstar`

Astronomy/SpaceMotion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [in] pv-vector (au, au/day) |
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

**Native result:** `int`.

**Call shape [`eraPvstar`](../astro.lm2#L836):**

```lm2
astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
```

**C implementation:** [pvstar.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-4)

Source: [erfa.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-321) · [LMX adapter: astro.lm2:818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-818) · [erfa.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-322) · [LMX adapter: astro.lm2:818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-818) · [pvstar.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-18) · [pvstar.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-20) · [pvstar.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-19) · [pvstar.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-14) · [pvstar.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-21) · [pvstar.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-17) · [pvstar.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-22)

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
| `pv` | `@[][3]double` | [out] position/velocity vector (m, m/s, CIRS) |

```c
void eraPvtob ( double elong , double phi , double height , double xp , double yp , double sp , double theta , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvtob`](../astro.lm2#L1914):**

```lm2
astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
```

**C implementation:** [pvtob.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-4)

Source: [erfa.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-167) · [LMX adapter: astro.lm2:1896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1896) · [pvtob.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-15) · [pvtob.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-17) · [pvtob.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-16) · [pvtob.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-23) · [pvtob.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-19) · [pvtob.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-20) · [pvtob.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_6255a08c7a492a19"></a>
## `eraPvu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `double` | [in] time interval |
| `pv` | `@[][3]double` | [in] pv-vector |
| `upv` | `@[][3]double` | [out] p updated, v unchanged |

```c
void eraPvu ( double dt , double pv [ 2 ] [ 3 ] , double upv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvu`](../astro.lm2#L1124):**

```lm2
astro\erfa\eraPvu(input_dt input_pv input_upv)
```

**C implementation:** [pvu.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-3)

Source: [erfa.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-513) · [LMX adapter: astro.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1116) · [pvu.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-12) · [pvu.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-13) · [pvu.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_173cbac2f675ecbe"></a>
## `eraPvup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `double` | [in] time interval |
| `pv` | `@[][3]double` | [in] pv-vector |
| `p` | `@[]double` | [out] p-vector |

```c
void eraPvup ( double dt , double pv [ 2 ] [ 3 ] , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvup`](../astro.lm2#L1149):**

```lm2
astro\erfa\eraPvup(input_dt input_pv input_p)
```

**C implementation:** [pvup.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-3)

Source: [erfa.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-514) · [LMX adapter: astro.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1141) · [pvup.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-12) · [pvup.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-16) · [pvup.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_62a289c32c42fc7f"></a>
## `eraPvxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[][3]double` | [in] first pv-vector |
| `b` | `@[][3]double` | [in] second pv-vector |
| `axb` | `@[][3]double` | [out] a x b |

```c
void eraPvxpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double axb [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPvxpv`](../astro.lm2#L385):**

```lm2
astro\erfa\eraPvxpv(input_a input_b input_axb)
```

**C implementation:** [pvxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-3)

Source: [erfa.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-515) · [LMX adapter: astro.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-377) · [pvxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-12) · [pvxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-16) · [pvxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_914b5519b824f9c3"></a>
## `eraPxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector |
| `b` | `@[]double` | [in] second p-vector |
| `axb` | `@[]double` | [out] a x b |

```c
void eraPxp ( double a [ 3 ] , double b [ 3 ] , double axb [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraPxp`](../astro.lm2#L488):**

```lm2
astro\erfa\eraPxp(input_a input_b input_axb)
```

**C implementation:** [pxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-3)

Source: [erfa.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-516) · [LMX adapter: astro.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-480) · [pxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-12) · [pxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-16) · [pxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-13)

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

**C implementation:** [refco.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-4)

Source: [erfa.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-169) · [LMX adapter: astro.lm2:2633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2633) · [refco.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-19) · [refco.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-25) · [refco.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-26) · [refco.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-21) · [refco.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-20) · [refco.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_0003c13aa1446c24"></a>
## `eraRm2v`

VectorMatrix/RotationVectors

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] rotation matrix |
| `w` | `@[]double` | [out] rotation vector |

```c
void eraRm2v ( double r [ 3 ] [ 3 ] , double w [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRm2v`](../astro.lm2#L915):**

```lm2
astro\erfa\eraRm2v(input_r input_w)
```

**C implementation:** [rm2v.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=en#line-3)

Source: [erfa.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-480) · [LMX adapter: astro.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-908) · [erfa.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-481) · [LMX adapter: astro.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-908) · [rm2v.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=en#line-12) · [rm2v.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1aad26e2bf9fe3b5"></a>
## `eraRv2m`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `@[]double` | [in] rotation vector |
| `r` | `@[][3]double` | [out] rotation matrix |

```c
void eraRv2m ( double w [ 3 ] , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRv2m`](../astro.lm2#L1005):**

```lm2
astro\erfa\eraRv2m(input_w input_r)
```

**C implementation:** [rv2m.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-3)

Source: [erfa.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-482) · [LMX adapter: astro.lm2:999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-999) · [rv2m.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-15) · [rv2m.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ffafccf0aa489ca5"></a>
## `eraRx`

VectorMatrix/BuildRotations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `phi` | `double` | [in] angle (radians) |
| `r` | `@[][3]double` | [in,out] r-matrix, rotated |

```c
void eraRx ( double phi , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRx`](../astro.lm2#L1191):**

```lm2
astro\erfa\eraRx(input_phi input_r)
```

**C implementation:** [rx.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=en#line-3)

Source: [erfa.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-452) · [LMX adapter: astro.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1184) · [erfa.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-453) · [LMX adapter: astro.lm2:1184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1184) · [rx.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=en#line-12) · [rx.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_13a0b2a5781299af"></a>
## `eraRxp`

VectorMatrix/MatrixVectorProducts

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix |
| `p` | `@[]double` | [in] p-vector |
| `rp` | `@[]double` | [out] r * p |

```c
void eraRxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double rp [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRxp`](../astro.lm2#L929):**

```lm2
astro\erfa\eraRxp(input_r input_p input_rp)
```

**C implementation:** [rxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-3)

Source: [erfa.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-474) · [LMX adapter: astro.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-920) · [erfa.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-475) · [LMX adapter: astro.lm2:920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-920) · [rxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-13) · [rxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-12) · [rxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_d4b1dfb196dac001"></a>
## `eraRxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix |
| `pv` | `@[][3]double` | [in] pv-vector |
| `rpv` | `@[][3]double` | [out] r * pv |

```c
void eraRxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double rpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRxpv`](../astro.lm2#L881):**

```lm2
astro\erfa\eraRxpv(input_r input_pv input_rpv)
```

**C implementation:** [rxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-3)

Source: [erfa.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-476) · [LMX adapter: astro.lm2:873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-873) · [rxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-13) · [rxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-12) · [rxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_9d724135dc16fb82"></a>
## `eraRxr`

VectorMatrix/MatrixOps

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[][3]double` | [in] first r-matrix |
| `b` | `@[][3]double` | [in] second r-matrix |
| `atb` | `@[][3]double` | [out] a * b |

```c
void eraRxr ( double a [ 3 ] [ 3 ] , double b [ 3 ] [ 3 ] , double atb [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRxr`](../astro.lm2#L417):**

```lm2
astro\erfa\eraRxr(input_a input_b input_atb)
```

**C implementation:** [rxr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-3)

Source: [erfa.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-470) · [LMX adapter: astro.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-408) · [erfa.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-471) · [LMX adapter: astro.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-408) · [rxr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-12) · [rxr.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-16) · [rxr.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-13)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2878fa4197ef9687"></a>
## `eraRy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] angle (radians) |
| `r` | `@[][3]double` | [in,out] r-matrix, rotated |

```c
void eraRy ( double theta , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRy`](../astro.lm2#L1211):**

```lm2
astro\erfa\eraRy(input_theta input_r)
```

**C implementation:** [ry.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-3)

Source: [erfa.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-454) · [LMX adapter: astro.lm2:1205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1205) · [ry.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-15) · [ry.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_7af55ce6e6145a79"></a>
## `eraRz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `psi` | `double` | [in] angle (radians) |
| `r` | `@[][3]double` | [in,out] r-matrix, rotated |

```c
void eraRz ( double psi , double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraRz`](../astro.lm2#L1201):**

```lm2
astro\erfa\eraRz(input_psi input_r)
```

**C implementation:** [rz.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-3)

Source: [erfa.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-455) · [LMX adapter: astro.lm2:1195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1195) · [rz.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-12) · [rz.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-15)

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

**C implementation:** [s00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-4)

Source: [erfa.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-289) · [LMX adapter: astro.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-156) · [s00.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-15) · [s00.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-16)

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

<a id="worked-capi_0afe551e5626306b"></a>
**LMX example · `eraS00a`**

Supply the Julian date of J2000.0 in two parts.

```lm2
double: day := 2451545.0
double: fraction := 0.0
double: measured := astro\erfa\eraS00a(day fraction)
```

To choose another instant in the same day, change only the fractional part.

**C implementation:** [s00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=en#line-3)

Source: [erfa.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-290) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [s00a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=en#line-14)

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

**C implementation:** [s00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=en#line-3)

Source: [erfa.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-291) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [s00b.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=en#line-14)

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

**C implementation:** [s06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-4)

Source: [erfa.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-292) · [LMX adapter: astro.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-156) · [s06.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-15) · [s06.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-16)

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

**C implementation:** [s06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=en#line-3)

Source: [erfa.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-293) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [s06a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_00e949a4d10d7562"></a>
## `eraS2c`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] longitude angle (radians) |
| `phi` | `double` | [in] latitude angle (radians) |
| `c` | `@[]double` | [out] direction cosines |

```c
void eraS2c ( double theta , double phi , double c [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2c`](../astro.lm2#L1625):**

```lm2
astro\erfa\eraS2c(input_theta input_phi input_c)
```

**C implementation:** [s2c.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-3)

Source: [erfa.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-496) · [LMX adapter: astro.lm2:1617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1617) · [s2c.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-16) · [s2c.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-13) · [s2c.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3c83e5d66dd6caa0"></a>
## `eraS2p`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `theta` | `double` | [in] longitude angle (radians) |
| `phi` | `double` | [in] latitude angle (radians) |
| `r` | `double` | [in] radial distance |
| `p` | `@[]double` | [out] Cartesian coordinates |

```c
void eraS2p ( double theta , double phi , double r , double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2p`](../astro.lm2#L1736):**

```lm2
astro\erfa\eraS2p(input_theta input_phi input_r input_p)
```

**C implementation:** [s2p.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-3)

Source: [erfa.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-497) · [LMX adapter: astro.lm2:1726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1726) · [s2p.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-17) · [s2p.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-13) · [s2p.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-14) · [s2p.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-12)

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
| `pv` | `@[][3]double` | [out] pv-vector |

```c
void eraS2pv ( double theta , double phi , double r , double td , double pd , double rd , double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2pv`](../astro.lm2#L1848):**

```lm2
astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
```

**C implementation:** [s2pv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-3)

Source: [erfa.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-498) · [LMX adapter: astro.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1832) · [s2pv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-18) · [s2pv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-15) · [s2pv.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-22) · [s2pv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-16) · [s2pv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-19) · [s2pv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-17) · [s2pv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_42e45fe6f38ba8f1"></a>
## `eraS2xpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `double` | [in] scalar to multiply position component by |
| `s2` | `double` | [in] scalar to multiply velocity component by |
| `pv` | `@[][3]double` | [in] pv-vector |
| `spv` | `@[][3]double` | [out] pv-vector: p scaled by s1, v scaled by s2 |

```c
void eraS2xpv ( double s1 , double s2 , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraS2xpv`](../astro.lm2#L1329):**

```lm2
astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
```

**C implementation:** [s2xpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-3)

Source: [erfa.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-517) · [LMX adapter: astro.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1319) · [s2xpv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-14) · [s2xpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-12) · [s2xpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-13) · [s2xpv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_790e032e5187fc2c"></a>
## `eraSepp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@[]double` | [in] first p-vector (not necessarily unit length) |
| `b` | `@[]double` | [in] second p-vector (not necessarily unit length) |

**LMX result type:** `double`.

```c
double eraSepp ( double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`eraSepp`](../astro.lm2#L513):**

```lm2
astro\erfa\eraSepp(input_a input_b)
```

**C implementation:** [sepp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-3)

Source: [erfa.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-487) · [LMX adapter: astro.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-492) · [sepp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-12) · [sepp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-13)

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

**C implementation:** [seps.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-3)

Source: [erfa.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-488) · [LMX adapter: astro.lm2:21](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-21) · [seps.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-12) · [seps.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-13) · [seps.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-14) · [seps.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-15)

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

**C implementation:** [erfadatextra.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-49)

Source: [erfaextra.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-75) · [LMX adapter: astro.lm2:3759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3759) · [erfadatextra.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-55) · [erfadatextra.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_829cb52971946b97"></a>
## `eraSofaVersion`

* Returns the orresponding SOFA version * as defined in configure.ac * in string format

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * eraSofaVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`eraSofaVersion`](../astro.lm2#L3775):**

```lm2
astro\erfa\eraSofaVersion()
```

**C implementation:** [erfaversion.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-40)

Source: [erfaextra.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-57) · [LMX adapter: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3769) · [erfaextra.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-62) · [LMX adapter: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3769)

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

**C implementation:** [sp00.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=en#line-4)

Source: [erfa.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-294) · [LMX adapter: astro.lm2:44](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-44) · [sp00.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=en#line-14)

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

**C implementation:** [starpm.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-4)

Source: [erfa.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-359) · [LMX adapter: astro.lm2:1993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1993) · [starpm.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-18) · [starpm.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-30) · [starpm.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-23) · [starpm.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-24) · [starpm.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-25) · [starpm.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-26) · [starpm.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-20) · [starpm.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-32) · [starpm.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-19) · [starpm.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-31) · [starpm.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-21) · [starpm.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-33) · [starpm.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-17) · [starpm.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-29) · [starpm.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-22) · [starpm.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-34)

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
| `pv` | `@[][3]double` | [out] pv-vector (au, au/day) |

**LMX result type:** `int`.

```c
int eraStarpv ( double ra , double dec , double pmr , double pmd , double px , double rv , double pv [ 2 ] [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraStarpv`](../astro.lm2#L1828):**

```lm2
astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
```

**C implementation:** [starpv.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-4)

Source: [erfa.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-324) · [LMX adapter: astro.lm2:1811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1811) · [starpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-16) · [starpv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-18) · [starpv.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-17) · [starpv.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-23) · [starpv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-19) · [starpv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-15) · [starpv.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_3e7ffb75bee67400"></a>
## `eraSxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | [in] scalar |
| `p` | `@[]double` | [in] p-vector |
| `sp` | `@[]double` | [out] s * p |

```c
void eraSxp ( double s , double p [ 3 ] , double sp [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraSxp`](../astro.lm2#L1245):**

```lm2
astro\erfa\eraSxp(input_s input_p input_sp)
```

**C implementation:** [sxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-3)

Source: [erfa.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-518) · [LMX adapter: astro.lm2:1237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1237) · [sxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-13) · [sxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-12) · [sxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_013c165b836e2c08"></a>
## `eraSxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | [in] scalar |
| `pv` | `@[][3]double` | [in] pv-vector |
| `spv` | `@[][3]double` | [out] s * pv |

```c
void eraSxpv ( double s , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraSxpv`](../astro.lm2#L1136):**

```lm2
astro\erfa\eraSxpv(input_s input_pv input_spv)
```

**C implementation:** [sxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-3)

Source: [erfa.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-519) · [LMX adapter: astro.lm2:1128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1128) · [sxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-13) · [sxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-12) · [sxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-16)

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

**C implementation:** [taitt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-4)

Source: [erfa.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-398) · [LMX adapter: astro.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3132) · [taitt.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-14) · [taitt.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-17)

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

**C implementation:** [taiut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-4)

Source: [erfa.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-399) · [LMX adapter: astro.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2861) · [taiut1.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-16) · [taiut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-15) · [taiut1.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-19)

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

**C implementation:** [taiutc.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-3)

Source: [erfa.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-401) · [LMX adapter: astro.lm2:3147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3147) · [taiutc.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-13) · [taiutc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-16)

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

**C implementation:** [tcbtdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-4)

Source: [erfa.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-402) · [LMX adapter: astro.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3162) · [tcbtdb.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-14) · [tcbtdb.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-17)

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

**C implementation:** [tcgtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-4)

Source: [erfa.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-403) · [LMX adapter: astro.lm2:3177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177) · [tcgtt.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-14) · [tcgtt.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-17)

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

**C implementation:** [tdbtcb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-4)

Source: [erfa.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-404) · [LMX adapter: astro.lm2:3192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3192) · [tdbtcb.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-17) · [tdbtcb.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-14)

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

**C implementation:** [tdbtt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-4)

Source: [erfa.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-405) · [LMX adapter: astro.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2878) · [tdbtt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-16) · [tdbtt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-15) · [tdbtt.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-19)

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

**C implementation:** [tf2a.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-5)

Source: [erfa.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-449) · [LMX adapter: astro.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-610) · [tf2a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-15) · [tf2a.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-16) · [tf2a.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-20) · [tf2a.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-14) · [tf2a.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-17)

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

**C implementation:** [tf2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-5)

Source: [erfa.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-450) · [LMX adapter: astro.lm2:593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-593) · [tf2d.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-20) · [tf2d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-15) · [tf2d.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-16) · [tf2d.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-14) · [tf2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_ab7954310ea5d9d6"></a>
## `eraTpors`

Astronomy/Gnomonic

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

**Native result:** `int`.

**Call shape [`eraTpors`](../astro.lm2#L2775):**

```lm2
astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
```

**C implementation:** [tpors.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-3)

Source: [erfa.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-430) · [LMX adapter: astro.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2751) · [erfa.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-431) · [LMX adapter: astro.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2751) · [tpors.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-16) · [tpors.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-19) · [tpors.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-20) · [tpors.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a55945cd2b0f7321"></a>
## `eraTporv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). |
| `v` | `@[]double` | [in] star's direction cosines |
| `v01` | `@[]double` | [out] tangent point's direction cosines, Solution 1 |
| `v02` | `@[]double` | [out] tangent point's direction cosines, Solution 2 |

**LMX result type:** `int`.

```c
int eraTporv ( double xi , double eta , double v [ 3 ] , double v01 [ 3 ] , double v02 [ 3 ] )
```

**Native result:** `int`.

**Call shape [`eraTporv`](../astro.lm2#L1643):**

```lm2
astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
```

**C implementation:** [tporv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-3)

Source: [erfa.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-433) · [LMX adapter: astro.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1630) · [tporv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-15) · [tporv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-16) · [tporv.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-19) · [tporv.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-20)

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

**C implementation:** [tpsts.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-3)

Source: [erfa.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-435) · [LMX adapter: astro.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2669) · [tpsts.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-19) · [tpsts.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-16) · [tpsts.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1a3f84e6700c045c"></a>
## `eraTpstv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xi` | `double` | [in] rectangular coordinates of star image (argument 1 of the source group `xi, eta`). |
| `eta` | `double` | [in] rectangular coordinates of star image (argument 2 of the source group `xi, eta`). |
| `v0` | `@[]double` | [in] tangent point's direction cosines |
| `v` | `@[]double` | [out] star's direction cosines |

```c
void eraTpstv ( double xi , double eta , double v0 [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTpstv`](../astro.lm2#L1658):**

```lm2
astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
```

**C implementation:** [tpstv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-3)

Source: [erfa.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-437) · [LMX adapter: astro.lm2:1648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1648) · [tpstv.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-14) · [tpstv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-18) · [tpstv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-15)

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

**C implementation:** [tpxes.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-3)

Source: [erfa.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-438) · [LMX adapter: astro.lm2:2557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2557) · [tpxes.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-15) · [tpxes.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-16) · [tpxes.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_2748d3262367a39b"></a>
## `eraTpxev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@[]double` | [in] direction cosines of star |
| `v0` | `@[]double` | [in] direction cosines of tangent point |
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

**C implementation:** [tpxev.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-3)

Source: [erfa.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-440) · [LMX adapter: astro.lm2:1043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1043) · [tpxev.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-18) · [tpxev.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-14) · [tpxev.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fe6e091c5096977d"></a>
## `eraTr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix |
| `rt` | `@[][3]double` | [out] transpose |

```c
void eraTr ( double r [ 3 ] [ 3 ] , double rt [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTr`](../astro.lm2#L427):**

```lm2
astro\erfa\eraTr(input_r input_rt)
```

**C implementation:** [tr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-3)

Source: [erfa.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-472) · [LMX adapter: astro.lm2:421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-421) · [tr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-12) · [tr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_e40fc85faea00690"></a>
## `eraTrxp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix |
| `p` | `@[]double` | [in] p-vector |
| `trp` | `@[]double` | [out] r^T * p |

```c
void eraTrxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double trp [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTrxp`](../astro.lm2#L941):**

```lm2
astro\erfa\eraTrxp(input_r input_p input_trp)
```

**C implementation:** [trxp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-3)

Source: [erfa.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-477) · [LMX adapter: astro.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-933) · [trxp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-13) · [trxp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-12) · [trxp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_39e7252d42c6300e"></a>
## `eraTrxpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [in] r-matrix |
| `pv` | `@[][3]double` | [in] pv-vector |
| `trpv` | `@[][3]double` | [out] r^T * pv |

```c
void eraTrxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double trpv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraTrxpv`](../astro.lm2#L893):**

```lm2
astro\erfa\eraTrxpv(input_r input_pv input_trpv)
```

**C implementation:** [trxpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-3)

Source: [erfa.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-478) · [LMX adapter: astro.lm2:885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-885) · [trxpv.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-13) · [trxpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-12) · [trxpv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-16)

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

**C implementation:** [tttai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-4)

Source: [erfa.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-407) · [LMX adapter: astro.lm2:3207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3207) · [tttai.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-17) · [tttai.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-14)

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

**C implementation:** [tttcg.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-4)

Source: [erfa.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-408) · [LMX adapter: astro.lm2:3222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3222) · [tttcg.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-17) · [tttcg.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-14)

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

**C implementation:** [tttdb.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-4)

Source: [erfa.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-409) · [LMX adapter: astro.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2912) · [tttdb.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-16) · [tttdb.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-19) · [tttdb.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-15)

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

**C implementation:** [ttut1.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-4)

Source: [erfa.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-411) · [LMX adapter: astro.lm2:2895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2895) · [ttut1.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-16) · [ttut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-15) · [ttut1.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-19)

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

**C implementation:** [ut1tai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-4)

Source: [erfa.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-413) · [LMX adapter: astro.lm2:2946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2946) · [ut1tai.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-16) · [ut1tai.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-19) · [ut1tai.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-15)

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

**C implementation:** [ut1tt.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-4)

Source: [erfa.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-415) · [LMX adapter: astro.lm2:2929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2929) · [ut1tt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-16) · [ut1tt.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-19) · [ut1tt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-15)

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

**C implementation:** [ut1utc.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-4)

Source: [erfa.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-417) · [LMX adapter: astro.lm2:2963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2963) · [ut1utc.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-16) · [ut1utc.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-15) · [ut1utc.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-19)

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

**C implementation:** [utctai.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-4)

Source: [erfa.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-419) · [LMX adapter: astro.lm2:3237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3237) · [utctai.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-17) · [utctai.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-14)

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

**C implementation:** [utcut1.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-3)

Source: [erfa.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-420) · [LMX adapter: astro.lm2:2980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2980) · [utcut1.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-15) · [utcut1.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-18) · [utcut1.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_a3fc426a4cda2cba"></a>
## `eraVersion`

* Returns the package version * as defined in configure.ac * in string format

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * eraVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`eraVersion`](../astro.lm2#L3781):**

```lm2
astro\erfa\eraVersion()
```

<details>
<summary>Details from the library documentation</summary>

config.h defines the version information macros;
it is auto-generated in the autotools build process.
without it, the macros have to be defined explicitly
in the call to the compiler.

</details>

**C implementation:** [erfaversion.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-20)

Source: [erfaversion.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-9) · [erfaextra.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-29) · [LMX adapter: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3769) · [erfaextra.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-34) · [LMX adapter: astro.lm2:3769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3769)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b4865be6302a62a2"></a>
## `eraVersionMajor`

* Returns the package major version * as defined in configure.ac * as integer

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMajor ( void )
```

**Native result:** `int`.

**Call shape [`eraVersionMajor`](../astro.lm2#L3790):**

```lm2
astro\erfa\eraVersionMajor()
```

**C implementation:** [erfaversion.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-25)

Source: [erfaextra.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-36) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784) · [erfaextra.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-41) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_fdd537f651c29220"></a>
## `eraVersionMicro`

* Returns the package micro version * as defined in configure.ac * as integer

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMicro ( void )
```

**Native result:** `int`.

**Call shape [`eraVersionMicro`](../astro.lm2#L3796):**

```lm2
astro\erfa\eraVersionMicro()
```

**C implementation:** [erfaversion.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-35)

Source: [erfaextra.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-50) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784) · [erfaextra.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-55) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_1912fd28910e6539"></a>
## `eraVersionMinor`

* Returns the package minor version * as defined in configure.ac * as integer

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int eraVersionMinor ( void )
```

**Native result:** `int`.

**Call shape [`eraVersionMinor`](../astro.lm2#L3802):**

```lm2
astro\erfa\eraVersionMinor()
```

**C implementation:** [erfaversion.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-30)

Source: [erfaextra.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-43) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784) · [erfaextra.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-48) · [LMX adapter: astro.lm2:3784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3784)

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

**C implementation:** [xy06.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-4)

Source: [erfa.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-295) · [LMX adapter: astro.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3089) · [xy06.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-14) · [xy06.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-17)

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

**C implementation:** [xys00a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-3)

Source: [erfa.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-296) · [LMX adapter: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3269) · [xys00a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-15) · [xys00a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-19) · [xys00a.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-18)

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

**C implementation:** [xys00b.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-3)

Source: [erfa.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-298) · [LMX adapter: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3269) · [xys00b.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-15) · [xys00b.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-19) · [xys00b.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-18)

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

**C implementation:** [xys06a.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-3)

Source: [erfa.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-300) · [LMX adapter: astro.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3269) · [xys06a.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-15) · [xys06a.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-19) · [xys06a.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_4066e082bc59350a"></a>
## `eraZp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@[]double` | [out] zero p-vector |

```c
void eraZp ( double p [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZp`](../astro.lm2#L530):**

```lm2
astro\erfa\eraZp(input_p)
```

**C implementation:** [zp.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=en#line-3)

Source: [erfa.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-466) · [LMX adapter: astro.lm2:526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-526) · [zp.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_5d0bd9d99c1e60d3"></a>
## `eraZpv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pv` | `@[][3]double` | [out] zero pv-vector |

```c
void eraZpv ( double pv [ 2 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZpv`](../astro.lm2#L403):**

```lm2
astro\erfa\eraZpv(input_pv)
```

**C implementation:** [zpv.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=en#line-3)

Source: [erfa.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-467) · [LMX adapter: astro.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-399) · [zpv.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)


<a id="method-capi_b944969d956b00fb"></a>
## `eraZr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[][3]double` | [out] r-matrix |

```c
void eraZr ( double r [ 3 ] [ 3 ] )
```

**Native result:** `void`.

**Call shape [`eraZr`](../astro.lm2#L441):**

```lm2
astro\erfa\eraZr(input_r)
```

**C implementation:** [zr.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=en#line-3)

Source: [erfa.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-468) · [LMX adapter: astro.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-431) · [zr.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=en#line-12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)
