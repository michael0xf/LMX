# control_extra:fusion — method reference

Pinned source version: `snapshot a8d7224f36a0`. License: MIT.

<a id="example"></a>
## LMX example · `FusionDegreesToRadians`

A full turn is 360 degrees. Convert half a turn to radians and halve it again.

```lm2
QuarterTurn:
    return: float
    run:
        const: float: degrees := 180.0
        float: halfTurn := sensor\fusion\FusionDegreesToRadians(degrees)
        return: halfTurn / 2.0
```

The conversion gives π radians for 180 degrees. A quarter turn is about 1.571 radians.

[`FusionDegreesToRadians`](#method-capi_dfee8ba25a523c7d)

## Practical examples

- [Heading from an orientation quaternion](#scenario-more_science_quaternion_heading)

## Function examples

[`FusionAhrsGetFlags`](#worked-capi_8e43735e0344f0a3) · [`FusionConventionToString`](#worked-capi_05764c99e17b0f39) · [`FusionVectorIsZero`](#worked-capi_dae2363464d74ddf)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

Returns the earth acceleration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionVector`.

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

**Result:** Earth acceleration in g.

**Call shape [`FusionAhrsGetEarthAcceleration`](../sensor.lm2#L225):**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
```

**C implementation:** [FusionAhrs.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-511)

Source: [FusionAhrs.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-506) · [FusionAhrs.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-127) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:127 (fusion: FusionAhrsGetEarthAcceleration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-127) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

Returns the flags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionAhrsFlags`.

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

**Result:** Flags.

**Call shape [`FusionAhrsGetFlags`](../sensor.lm2#L192):**

```lm2
sensor\fusion\FusionAhrsGetFlags(input_ahrs)
```

<a id="worked-capi_8e43735e0344f0a3"></a>
**LMX example · `FusionAhrsGetFlags`**

Collect the inputs of `FusionAhrsGetFlags` in one method description.

```lm2
ReadFusionAhrsGetFlags:
    const: @sensor\fusion\FusionAhrs: ahrs
    return: sensor\fusion\FusionAhrsFlags
    run:
        return: sensor\fusion\FusionAhrsGetFlags(ahrs)
```

Calling `run` yields a `FusionAhrsFlags` value that another method of the same input type can receive.

**C implementation:** [FusionAhrs.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-558)

Source: [FusionAhrs.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-553) · [FusionAhrs.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-131) · [LMX adapter: sensor.lm2:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-185)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:131 (fusion: FusionAhrsGetFlags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-131) · [LMX adapter: sensor.lm2:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-185)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

Returns the direction of gravity.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionVector`.

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

**Result:** Direction of gravity as a unit vector.

**Call shape [`FusionAhrsGetGravity`](../sensor.lm2#L232):**

```lm2
sensor\fusion\FusionAhrsGetGravity(input_ahrs)
```

**C implementation:** [FusionAhrs.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-493)

Source: [FusionAhrs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-488) · [FusionAhrs.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-123) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:123 (fusion: FusionAhrsGetGravity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-123) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

Returns the internal states.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionAhrsInternalStates`.

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

**Result:** Internal states.

**Call shape [`FusionAhrsGetInternalStates`](../sensor.lm2#L203):**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
```

**C implementation:** [FusionAhrs.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-541)

Source: [FusionAhrs.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-536) · [FusionAhrs.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-129) · [LMX adapter: sensor.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-196)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:129 (fusion: FusionAhrsGetInternalStates)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-129) · [LMX adapter: sensor.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-196)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

Returns the linear acceleration.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionVector`.

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

**Result:** Linear acceleration in g.

**Call shape [`FusionAhrsGetLinearAcceleration`](../sensor.lm2#L239):**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
```

**C implementation:** [FusionAhrs.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-502)

Source: [FusionAhrs.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-497) · [FusionAhrs.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-125) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:125 (fusion: FusionAhrsGetLinearAcceleration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-125) · [LMX adapter: sensor.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-218)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

Returns the quaternion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

**LMX result type:** `FusionQuaternion`.

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

**Result:** Quaternion.

**Call shape [`FusionAhrsGetQuaternion`](../sensor.lm2#L214):**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
```

**C implementation:** [FusionAhrs.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-475)

Source: [FusionAhrs.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-470) · [FusionAhrs.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-119) · [LMX adapter: sensor.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-207)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:119 (fusion: FusionAhrsGetQuaternion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-119) · [LMX adapter: sensor.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-207)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

Initialises the AHRS structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

**Native result:** `void`.

**Call shape [`FusionAhrsInitialise`](../sensor.lm2#L61):**

```lm2
sensor\fusion\FusionAhrsInitialise(input_ahrs)
```

**C implementation:** [FusionAhrs.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-69)

Source: [FusionAhrs.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-65) · [FusionAhrs.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-103) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:103 (fusion: FusionAhrsInitialise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-103) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

Restarts the AHRS algorithm.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

**Native result:** `void`.

**Call shape [`FusionAhrsRestart`](../sensor.lm2#L67):**

```lm2
sensor\fusion\FusionAhrsRestart(input_ahrs)
```

**C implementation:** [FusionAhrs.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-117)

Source: [FusionAhrs.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-113) · [FusionAhrs.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-109) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:109 (fusion: FusionAhrsRestart)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-109) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

Sets the heading.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `heading` | `const: float` | Heading in degrees. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

**Native result:** `void`.

**Call shape [`FusionAhrsSetHeading`](../sensor.lm2#L594):**

```lm2
sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
```

**C implementation:** [FusionAhrs.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-573)

Source: [FusionAhrs.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-568) · [FusionAhrs.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-133) · [LMX adapter: sensor.lm2:587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-587)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:133 (fusion: FusionAhrsSetHeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-133) · [LMX adapter: sensor.lm2:587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-587)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

Sets the quaternion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `quaternion` | `const: FusionQuaternion` | Quaternion. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

**Native result:** `void`.

**Call shape [`FusionAhrsSetQuaternion`](../sensor.lm2#L540):**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
```

**C implementation:** [FusionAhrs.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-484)

Source: [FusionAhrs.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-479) · [FusionAhrs.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-121) · [LMX adapter: sensor.lm2:533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-533)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:121 (fusion: FusionAhrsSetQuaternion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-121) · [LMX adapter: sensor.lm2:533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-533)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `samplePeriod` | `const: float` | Sample period in seconds. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

**Native result:** `void`.

**Call shape [`FusionAhrsSetSamplePeriod`](../sensor.lm2#L606):**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
```

**C implementation:** [FusionAhrs.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-109)

Source: [FusionAhrs.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-102) · [FusionAhrs.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-107) · [LMX adapter: sensor.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-598)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:107 (fusion: FusionAhrsSetSamplePeriod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-107) · [LMX adapter: sensor.lm2:598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-598)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

Sets the settings.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `settings` | `const: @FusionAhrsSettings` | Settings. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

**Native result:** `void`.

**Call shape [`FusionAhrsSetSettings`](../sensor.lm2#L528):**

```lm2
sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
```

**C implementation:** [FusionAhrs.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-79)

Source: [FusionAhrs.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-74) · [FusionAhrs.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-105) · [LMX adapter: sensor.lm2:521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-521)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:105 (fusion: FusionAhrsSetSettings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-105) · [LMX adapter: sensor.lm2:521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-521)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

**Native result:** `void`.

**Call shape [`FusionAhrsSkipStartup`](../sensor.lm2#L74):**

```lm2
sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
```

**C implementation:** [FusionAhrs.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-142)

Source: [FusionAhrs.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-137) · [FusionAhrs.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-111) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:111 (fusion: FusionAhrsSkipStartup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-111) · [LMX adapter: sensor.lm2:56](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-56)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `gyroscope` | `const: FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const: FusionVector` | Accelerometer in g. |
| `magnetometer` | `const: FusionVector` | Magnetometer in any calibrated units. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

**Native result:** `void`.

**Call shape [`FusionAhrsUpdate`](../sensor.lm2#L567):**

```lm2
sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
```

**C implementation:** [FusionAhrs.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-155)

Source: [FusionAhrs.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-147) · [FusionAhrs.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-113) · [LMX adapter: sensor.lm2:558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-558)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:113 (fusion: FusionAhrsUpdate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-113) · [LMX adapter: sensor.lm2:558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-558)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `gyroscope` | `const: FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const: FusionVector` | Accelerometer in g. |
| `heading` | `const: float` | Heading in degrees. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

**Native result:** `void`.

**Call shape [`FusionAhrsUpdateExternalHeading`](../sensor.lm2#L582):**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
```

**C implementation:** [FusionAhrs.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-450)

Source: [FusionAhrs.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-442) · [FusionAhrs.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-117) · [LMX adapter: sensor.lm2:572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-572)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:117 (fusion: FusionAhrsUpdateExternalHeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-117) · [LMX adapter: sensor.lm2:572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-572)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

Updates the AHRS algorithm using the gyroscope and accelerometer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `const: @FusionAhrs` | AHRS structure. |
| `gyroscope` | `const: FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const: FusionVector` | Accelerometer in g. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

**Native result:** `void`.

**Call shape [`FusionAhrsUpdateNoMagnetometer`](../sensor.lm2#L553):**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
```

**C implementation:** [FusionAhrs.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-433)

Source: [FusionAhrs.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-427) · [FusionAhrs.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-115) · [LMX adapter: sensor.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-545)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionAhrs.h:115 (fusion: FusionAhrsUpdateNoMagnetometer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-115) · [LMX adapter: sensor.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-545)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: float` | Value. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

**Result:** Arc sine of the value.

**Call shape [`FusionArcSin`](../sensor.lm2#L504):**

```lm2
sensor\fusion\FusionArcSin(input_value)
```

**Implementation in header:** [FusionMath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145) · [LMX adapter: sensor.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-497)

Source: [FusionMath.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-139) · [LMX adapter: sensor.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-497) · [FusionMath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145) · [LMX adapter: sensor.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-497)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:145 (fusion: FusionArcSin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145) · [LMX adapter: sensor.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-497)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

Returns the gyroscope offset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `const: @FusionBias` | Bias structure. |

**LMX result type:** `FusionVector`.

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

**Result:** Gyroscope offset in degrees per second.

**Call shape [`FusionBiasGetOffset`](../sensor.lm2#L251):**

```lm2
sensor\fusion\FusionBiasGetOffset(input_bias)
```

**C implementation:** [FusionBias.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-90)

Source: [FusionBias.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-85) · [FusionBias.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-53) · [LMX adapter: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionBias.h:53 (fusion: FusionBiasGetOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-53) · [LMX adapter: sensor.lm2:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

Initialises the bias structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `const: @FusionBias` | Bias structure. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

**Native result:** `void`.

**Call shape [`FusionBiasInitialise`](../sensor.lm2#L108):**

```lm2
sensor\fusion\FusionBiasInitialise(input_bias)
```

**C implementation:** [FusionBias.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-37)

Source: [FusionBias.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-33) · [FusionBias.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-47) · [LMX adapter: sensor.lm2:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-103)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionBias.h:47 (fusion: FusionBiasInitialise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-47) · [LMX adapter: sensor.lm2:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-103)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

Sets the gyroscope offset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `const: @FusionBias` | Bias structure. |
| `offset` | `const: FusionVector` | Gyroscope offset in degrees per second. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

**Native result:** `void`.

**Call shape [`FusionBiasSetOffset`](../sensor.lm2#L645):**

```lm2
sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
```

**C implementation:** [FusionBias.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-99)

Source: [FusionBias.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-94) · [FusionBias.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-55) · [LMX adapter: sensor.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-638)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionBias.h:55 (fusion: FusionBiasSetOffset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-55) · [LMX adapter: sensor.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-638)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

Sets the settings.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `const: @FusionBias` | Bias structure. |
| `settings` | `const: @FusionBiasSettings` | Settings. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

**Native result:** `void`.

**Call shape [`FusionBiasSetSettings`](../sensor.lm2#L633):**

```lm2
sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
```

**C implementation:** [FusionBias.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-48)

Source: [FusionBias.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-43) · [FusionBias.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-49) · [LMX adapter: sensor.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-626)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionBias.h:49 (fusion: FusionBiasSetSettings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-49) · [LMX adapter: sensor.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-626)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `const: @FusionBias` | Bias structure. |
| `gyroscope` | `FusionVector` | Gyroscope in degrees per second. |

**LMX result type:** `FusionVector`.

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

**Result:** Offset-corrected gyroscope in degrees per second.

**Call shape [`FusionBiasUpdate`](../sensor.lm2#L621):**

```lm2
sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
```

**C implementation:** [FusionBias.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-62)

Source: [FusionBias.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-54) · [FusionBias.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-51) · [LMX adapter: sensor.lm2:611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-611)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionBias.h:51 (fusion: FusionBiasUpdate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-51) · [LMX adapter: sensor.lm2:611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-611)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

Calculates magnetic heading.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accelerometer` | `const: FusionVector` | Accelerometer in any calibrated units. |
| `magnetometer` | `const: FusionVector` | Magnetometer in any calibrated units. |
| `convention` | `const: FusionConvention` | Earth axes convention. |

**LMX result type:** `float`.

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

**Result:** Magnetic heading in degrees.

**Call shape [`FusionCompass`](../sensor.lm2#L763):**

```lm2
sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
```

**C implementation:** [FusionCompass.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=en#line-23)

Source: [FusionCompass.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=en#line-16) · [FusionCompass.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.h&lang=en#line-19) · [LMX adapter: sensor.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

Returns a string representation of the earth axes convention.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convention` | `const: FusionConvention` | Earth axes convention. |

**LMX result type:** `const: @char`.

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

**Result:** String representation of the earth axes convention.

**Call shape [`FusionConventionToString`](../sensor.lm2#L263):**

```lm2
sensor\fusion\FusionConventionToString(input_convention)
```

<a id="worked-capi_05764c99e17b0f39"></a>
**LMX example · `FusionConventionToString`**

Save the address returned by `FusionConventionToString` and check it before accessing the data.

```lm2
const: @char: address := sensor\fusion\FusionConventionToString(convention)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [FusionConvention.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=en#line-20)

Source: [FusionConvention.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=en#line-15) · [FusionConvention.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.h&lang=en#line-26) · [LMX adapter: sensor.lm2:256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-256)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

Converts degrees to radians.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `degrees` | `const: float` | Degrees. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionDegreesToRadians ( const float degrees )
```

**Result:** Radians.

**LMX example:**

```lm2
sensor\fusion\FusionDegreesToRadians(180.0)
```

Expected result — `3.141592653589793`.

**Call shape [`FusionDegreesToRadians`](../sensor.lm2#L482):**

```lm2
sensor\fusion\FusionDegreesToRadians(input_degrees)
```

**Implementation in header:** [FusionMath.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123) · [LMX adapter: sensor.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-475)

Source: [FusionMath.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-118) · [LMX adapter: sensor.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-475) · [FusionMath.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123) · [LMX adapter: sensor.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-475)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:123 (fusion: FusionDegreesToRadians)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123) · [LMX adapter: sensor.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-475)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: float` | Operand. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

**Result:** Reciprocal of the square root of x.

**Call shape [`FusionFastInverseSqrt`](../sensor.lm2#L516):**

```lm2
sensor\fusion\FusionFastInverseSqrt(input_x)
```

**Implementation in header:** [FusionMath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166) · [LMX adapter: sensor.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-508)

Source: [FusionMath.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-160) · [LMX adapter: sensor.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-508) · [FusionMath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166) · [LMX adapter: sensor.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:166 (fusion: FusionFastInverseSqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166) · [LMX adapter: sensor.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-508)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

Returns the multiplication of a matrix and a vector: M * v.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: FusionMatrix` | Matrix. |
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

**Result:** Multiplication of a matrix and a vector.

**Call shape [`FusionMatrixMultiply`](../sensor.lm2#L659):**

```lm2
sensor\fusion\FusionMatrixMultiply(input_m input_v)
```

**Implementation in header:** [FusionMath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512) · [LMX adapter: sensor.lm2:650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-650)

Source: [FusionMath.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-506) · [LMX adapter: sensor.lm2:650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-650) · [FusionMath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512) · [LMX adapter: sensor.lm2:650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-650)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:512 (fusion: FusionMatrixMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512) · [LMX adapter: sensor.lm2:650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-650)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

Returns a scaled matrix.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `const: FusionMatrix` | Matrix. |
| `s` | `const: float` | Scalar. |

**LMX result type:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

**Result:** Scaled matrix.

**Call shape [`FusionMatrixScale`](../sensor.lm2#L673):**

```lm2
sensor\fusion\FusionMatrixScale(input_m input_s)
```

**Implementation in header:** [FusionMath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489) · [LMX adapter: sensor.lm2:664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-664)

Source: [FusionMath.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-483) · [LMX adapter: sensor.lm2:664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-664) · [FusionMath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489) · [LMX adapter: sensor.lm2:664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:489 (fusion: FusionMatrixScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489) · [LMX adapter: sensor.lm2:664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-664)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

Gyroscope and accelerometer sensor model.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uncalibrated` | `const: FusionVector` | Uncalibrated gyroscope or accelerometer. |
| `misalignment` | `const: FusionMatrix` | Misalignment matrix. |
| `sensitivity` | `const: FusionVector` | Sensitivity. |
| `offset` | `const: FusionVector` | Offset. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

**Result:** Calibrated gyroscope or accelerometer.

**Call shape [`FusionModelInertial`](../sensor.lm2#L734):**

```lm2
sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
```

**Implementation in header:** [FusionModel.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-27) · [LMX adapter: sensor.lm2:722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-722)

Source: [FusionModel.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-19) · [LMX adapter: sensor.lm2:722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-722) · [FusionModel.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-27) · [LMX adapter: sensor.lm2:722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-722)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

Magnetometer sensor model.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uncalibrated` | `const: FusionVector` | Uncalibrated magnetometer. |
| `softIronMatrix` | `const: FusionMatrix` | Soft-iron matrix. |
| `hardIronOffset` | `const: FusionVector` | Hard-iron offset. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

**Result:** Calibrated magnetometer.

**Call shape [`FusionModelMagnetic`](../sensor.lm2#L717):**

```lm2
sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
```

**Implementation in header:** [FusionModel.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-38) · [LMX adapter: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-706)

Source: [FusionModel.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-31) · [LMX adapter: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-706) · [FusionModel.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-38) · [LMX adapter: sensor.lm2:706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-706)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

Returns the sum of two quaternions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionQuaternion` | Quaternion a. |
| `b` | `const: FusionQuaternion` | Quaternion b. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

**Result:** Sum of two quaternions.

**Call shape [`FusionQuaternionAdd`](../sensor.lm2#L276):**

```lm2
sensor\fusion\FusionQuaternionAdd(input_a input_b)
```

**Implementation in header:** [FusionMath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

Source: [FusionMath.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-341) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268) · [FusionMath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:347 (fusion: FusionQuaternionAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

Returns the Hadamard (element-wise) product.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionQuaternion` | Quaternion a. |
| `b` | `const: FusionQuaternion` | Quaternion b. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

**Result:** Hadamard (element-wise) product.

**Call shape [`FusionQuaternionHadamard`](../sensor.lm2#L284):**

```lm2
sensor\fusion\FusionQuaternionHadamard(input_a input_b)
```

**Implementation in header:** [FusionMath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

Source: [FusionMath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-386) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268) · [FusionMath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:392 (fusion: FusionQuaternionHadamard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

Returns the quaternion norm.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

**Result:** Quaternion norm.

**Call shape [`FusionQuaternionNorm`](../sensor.lm2#L336):**

```lm2
sensor\fusion\FusionQuaternionNorm(input_q)
```

**Implementation in header:** [FusionMath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

Source: [FusionMath.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-458) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329) · [FusionMath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:463 (fusion: FusionQuaternionNorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

Returns the quaternion norm squared.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

**Result:** Quaternion norm squared.

**Call shape [`FusionQuaternionNormSquared`](../sensor.lm2#L343):**

```lm2
sensor\fusion\FusionQuaternionNormSquared(input_q)
```

**Implementation in header:** [FusionMath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

Source: [FusionMath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-449) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329) · [FusionMath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:454 (fusion: FusionQuaternionNormSquared)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

Returns the normalised quaternion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

**Result:** Normalised quaternion.

**Call shape [`FusionQuaternionNormalise`](../sensor.lm2#L325):**

```lm2
sensor\fusion\FusionQuaternionNormalise(input_q)
```

**Implementation in header:** [FusionMath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472) · [LMX adapter: sensor.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-318)

Source: [FusionMath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-467) · [LMX adapter: sensor.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-318) · [FusionMath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472) · [LMX adapter: sensor.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-318)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:472 (fusion: FusionQuaternionNormalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472) · [LMX adapter: sensor.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-318)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

Returns the quaternion product: a * b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionQuaternion` | Quaternion a. |
| `b` | `const: FusionQuaternion` | Quaternion b. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

**Result:** Quaternion product.

**Call shape [`FusionQuaternionProduct`](../sensor.lm2#L292):**

```lm2
sensor\fusion\FusionQuaternionProduct(input_a input_b)
```

**Implementation in header:** [FusionMath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

Source: [FusionMath.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-404) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268) · [FusionMath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:410 (fusion: FusionQuaternionProduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410) · [LMX adapter: sensor.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-268)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

Returns a scaled quaternion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |
| `s` | `const: float` | Scalar. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

**Result:** Scaled quaternion.

**Call shape [`FusionQuaternionScale`](../sensor.lm2#L701):**

```lm2
sensor\fusion\FusionQuaternionScale(input_q input_s)
```

**Implementation in header:** [FusionMath.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365) · [LMX adapter: sensor.lm2:692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-692)

Source: [FusionMath.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-359) · [LMX adapter: sensor.lm2:692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-692) · [FusionMath.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365) · [LMX adapter: sensor.lm2:692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-692)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:365 (fusion: FusionQuaternionScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365) · [LMX adapter: sensor.lm2:692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-692)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

Returns the sum of the elements.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

**Result:** Sum of the elements.

**Call shape [`FusionQuaternionSum`](../sensor.lm2#L350):**

```lm2
sensor\fusion\FusionQuaternionSum(input_q)
```

**Implementation in header:** [FusionMath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

Source: [FusionMath.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-377) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329) · [FusionMath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:382 (fusion: FusionQuaternionSum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382) · [LMX adapter: sensor.lm2:329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-329)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

Converts a quaternion to Euler angles.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `FusionEuler`.

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

**Result:** Euler angles.

**Call shape [`FusionQuaternionToEuler`](../sensor.lm2#L303):**

```lm2
sensor\fusion\FusionQuaternionToEuler(input_q)
```

<details>
<summary>Details from the library documentation</summary>

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168.

</details>

**Implementation in header:** [FusionMath.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571) · [LMX adapter: sensor.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-296)

Source: [FusionMath.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-562) · [LMX adapter: sensor.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-296) · [FusionMath.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571) · [LMX adapter: sensor.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-296)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:571 (fusion: FusionQuaternionToEuler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571) · [LMX adapter: sensor.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-296)

<a id="scenario-more_science_quaternion_heading"></a>
**Heading from an orientation quaternion**

The quaternion (√½,0,0,√½) describes a 90° rotation about the vertical axis. Convert it to Euler angles: roll, pitch, and yaw.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/sensor.lm2"
include: "../bindings/math.lm2"

QuaternionHeading:
    return: int
    run:
        sensor\fusion\FusionQuaternion: q
        q\element\w := 0.7071067811865475
        q\element\x := 0
        q\element\y := 0
        q\element\z := 0.7071067811865475
        sensor\fusion\FusionEuler: angles := sensor\FusionQuaternionToEuler(q)
        Standard\assert(math.fabsf(angles\angle\roll) < 0.001)
        Standard\assert(math.fabsf(angles\angle\pitch) < 0.001)
        Standard\assert(math.fabsf(angles\angle\yaw - 90.0) < 0.001)
        Standard\puts("roll = 0 deg; pitch = 0 deg; yaw = 90 deg")
        return: 0
```

Roll and pitch are zero, and yaw is 90° within 0.001°. This conversion presents sensor orientation as familiar angles.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

Converts a quaternion to a rotation matrix.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |

**LMX result type:** `FusionMatrix`.

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

**Result:** Rotation matrix.

**Call shape [`FusionQuaternionToMatrix`](../sensor.lm2#L314):**

```lm2
sensor\fusion\FusionQuaternionToMatrix(input_q)
```

<details>
<summary>Details from the library documentation</summary>

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168. The matrix is the transpose of that shown in the book.

</details>

**Implementation in header:** [FusionMath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539) · [LMX adapter: sensor.lm2:307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-307)

Source: [FusionMath.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-530) · [LMX adapter: sensor.lm2:307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-307) · [FusionMath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539) · [LMX adapter: sensor.lm2:307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-307)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:539 (fusion: FusionQuaternionToMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539) · [LMX adapter: sensor.lm2:307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-307)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: FusionQuaternion` | Quaternion. |
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `FusionQuaternion`.

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

**Result:** Quaternion-vector product.

**Call shape [`FusionQuaternionVectorProduct`](../sensor.lm2#L687):**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
```

**Implementation in header:** [FusionMath.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433) · [LMX adapter: sensor.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-678)

Source: [FusionMath.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-426) · [LMX adapter: sensor.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-678) · [FusionMath.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433) · [LMX adapter: sensor.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-678)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:433 (fusion: FusionQuaternionVectorProduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433) · [LMX adapter: sensor.lm2:678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-678)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

Converts radians to degrees.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `const: float` | Radians. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

**Result:** Degrees.

**Call shape [`FusionRadiansToDegrees`](../sensor.lm2#L493):**

```lm2
sensor\fusion\FusionRadiansToDegrees(input_radians)
```

**Implementation in header:** [FusionMath.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132) · [LMX adapter: sensor.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-486)

Source: [FusionMath.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-127) · [LMX adapter: sensor.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-486) · [FusionMath.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132) · [LMX adapter: sensor.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-486)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:132 (fusion: FusionRadiansToDegrees)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132) · [LMX adapter: sensor.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-486)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

Remaps the sensor axes to the body frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sensor` | `const: FusionVector` | Sensor. |
| `alignment` | `const: FusionRemapAlignment` | Alignment. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

**Result:** Sensor remapped to the body frame.

**Call shape [`FusionRemap`](../sensor.lm2#L748):**

```lm2
sensor\fusion\FusionRemap(input_sensor input_alignment)
```

**Implementation in header:** [FusionRemap.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-66) · [LMX adapter: sensor.lm2:739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-739)

Source: [FusionRemap.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-60) · [LMX adapter: sensor.lm2:739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-739) · [FusionRemap.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-66) · [LMX adapter: sensor.lm2:739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-739)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

Returns a string representation of the alignment.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alignment` | `const: FusionRemapAlignment` | Alignment. |

**LMX result type:** `const: @char`.

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

**Result:** String representation of the alignment.

**Call shape [`FusionRemapAlignmentToString`](../sensor.lm2#L362):**

```lm2
sensor\fusion\FusionRemapAlignmentToString(input_alignment)
```

**C implementation:** [FusionRemap.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=en#line-20)

Source: [FusionRemap.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=en#line-15) · [FusionRemap.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-55) · [LMX adapter: sensor.lm2:355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-355)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

Returns the sum of two vectors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

**Result:** Sum of two vectors.

**Call shape [`FusionVectorAdd`](../sensor.lm2#L375):**

```lm2
sensor\fusion\FusionVectorAdd(input_a input_b)
```

**Implementation in header:** [FusionMath.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

Source: [FusionMath.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-203) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367) · [FusionMath.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:209 (fusion: FusionVectorAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

Returns the cross product: a cross b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

**Result:** Cross product.

**Call shape [`FusionVectorCross`](../sensor.lm2#L383):**

```lm2
sensor\fusion\FusionVectorCross(input_a input_b)
```

**Implementation in header:** [FusionMath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

Source: [FusionMath.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-280) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367) · [FusionMath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:286 (fusion: FusionVectorCross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

Returns the dot product.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

**Result:** Dot product.

**Call shape [`FusionVectorDot`](../sensor.lm2#L411):**

```lm2
sensor\fusion\FusionVectorDot(input_a input_b)
```

**Implementation in header:** [FusionMath.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303) · [LMX adapter: sensor.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403)

Source: [FusionMath.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-297) · [LMX adapter: sensor.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403) · [FusionMath.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303) · [LMX adapter: sensor.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:303 (fusion: FusionVectorDot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303) · [LMX adapter: sensor.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

Returns true if the vectors are equal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

**Result:** True if the vectors are equal.

**Call shape [`FusionVectorEqual`](../sensor.lm2#L423):**

```lm2
sensor\fusion\FusionVectorEqual(input_a input_b)
```

**Implementation in header:** [FusionMath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197) · [LMX adapter: sensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-415)

Source: [FusionMath.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-191) · [LMX adapter: sensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-415) · [FusionMath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197) · [LMX adapter: sensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-415)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:197 (fusion: FusionVectorEqual)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197) · [LMX adapter: sensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-415)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

Returns the Hadamard (element-wise) product.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

**Result:** Hadamard (element-wise) product.

**Call shape [`FusionVectorHadamard`](../sensor.lm2#L391):**

```lm2
sensor\fusion\FusionVectorHadamard(input_a input_b)
```

**Implementation in header:** [FusionMath.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

Source: [FusionMath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-263) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367) · [FusionMath.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:269 (fusion: FusionVectorHadamard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

Returns true if the vector is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `native_bool`.

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

**Result:** True if the vector is zero.

**Call shape [`FusionVectorIsZero`](../sensor.lm2#L470):**

```lm2
sensor\fusion\FusionVectorIsZero(input_v)
```

<a id="worked-capi_dae2363464d74ddf"></a>
**LMX example · `FusionVectorIsZero`**

Record the answer from `FusionVectorIsZero` and count true results.

```lm2
int: matches := 0
native_bool: flag := sensor\fusion\FusionVectorIsZero(v)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [FusionMath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187) · [LMX adapter: sensor.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-463)

Source: [FusionMath.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-182) · [LMX adapter: sensor.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-463) · [FusionMath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187) · [LMX adapter: sensor.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:187 (fusion: FusionVectorIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187) · [LMX adapter: sensor.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-463)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

Returns the vector magnitude.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

**Result:** Vector magnitude.

**Call shape [`FusionVectorNorm`](../sensor.lm2#L445):**

```lm2
sensor\fusion\FusionVectorNorm(input_v)
```

**Implementation in header:** [FusionMath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

Source: [FusionMath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-316) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438) · [FusionMath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:321 (fusion: FusionVectorNorm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

Returns the vector magnitude squared.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

**Result:** Vector magnitude squared.

**Call shape [`FusionVectorNormSquared`](../sensor.lm2#L452):**

```lm2
sensor\fusion\FusionVectorNormSquared(input_v)
```

**Implementation in header:** [FusionMath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

Source: [FusionMath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-307) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438) · [FusionMath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:312 (fusion: FusionVectorNormSquared)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

Returns the normalised vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

**Result:** Normalised vector.

**Call shape [`FusionVectorNormalise`](../sensor.lm2#L434):**

```lm2
sensor\fusion\FusionVectorNormalise(input_v)
```

**Implementation in header:** [FusionMath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330) · [LMX adapter: sensor.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-427)

Source: [FusionMath.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-325) · [LMX adapter: sensor.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-427) · [FusionMath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330) · [LMX adapter: sensor.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-427)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:330 (fusion: FusionVectorNormalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330) · [LMX adapter: sensor.lm2:427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-427)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

Returns a scaled vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |
| `s` | `const: float` | Scalar. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

**Result:** Scaled vector.

**Call shape [`FusionVectorScale`](../sensor.lm2#L777):**

```lm2
sensor\fusion\FusionVectorScale(input_v input_s)
```

**Implementation in header:** [FusionMath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243) · [LMX adapter: sensor.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-768)

Source: [FusionMath.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-237) · [LMX adapter: sensor.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-768) · [FusionMath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243) · [LMX adapter: sensor.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-768)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:243 (fusion: FusionVectorScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243) · [LMX adapter: sensor.lm2:768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-768)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

Returns the subtraction of two vectors: a - b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: FusionVector` | Vector a. |
| `b` | `const: FusionVector` | Vector b. |

**LMX result type:** `FusionVector`.

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

**Result:** Subtraction of two vectors.

**Call shape [`FusionVectorSubtract`](../sensor.lm2#L399):**

```lm2
sensor\fusion\FusionVectorSubtract(input_a input_b)
```

**Implementation in header:** [FusionMath.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

Source: [FusionMath.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-220) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367) · [FusionMath.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:226 (fusion: FusionVectorSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226) · [LMX adapter: sensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-367)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

Returns the sum of the elements.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `const: FusionVector` | Vector. |

**LMX result type:** `float`.

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

**Result:** Sum of the elements.

**Call shape [`FusionVectorSum`](../sensor.lm2#L459):**

```lm2
sensor\fusion\FusionVectorSum(input_v)
```

**Implementation in header:** [FusionMath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

Source: [FusionMath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-254) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438) · [FusionMath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [C source: FusionMath.h:259 (fusion: FusionVectorSum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259) · [LMX adapter: sensor.lm2:438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-438)
