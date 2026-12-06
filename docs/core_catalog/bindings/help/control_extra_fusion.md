# control_extra:fusion — method reference

Pinned source version: `snapshot a8d7224f36a0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

Returns the earth acceleration.

**Result:** Earth acceleration in g.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

Returns the flags.

**Result:** Flags.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetFlags(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

Returns the direction of gravity.

**Result:** Direction of gravity as a unit vector.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetGravity(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

Returns the internal states.

**Result:** Internal states.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

Returns the linear acceleration.

**Result:** Linear acceleration in g.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `const FusionAhrs * const` | AHRS structure. |

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

Returns the quaternion.

**Result:** Quaternion.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

Initialises the AHRS structure.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsInitialise(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

Restarts the AHRS algorithm.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsRestart(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `heading` | `const float` | Heading in degrees. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

Sets the heading.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsSetHeading(ahrs := input_ahrs; heading := input_heading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `quaternion` | `const FusionQuaternion` | Quaternion. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

Sets the quaternion.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(ahrs := input_ahrs; quaternion := input_quaternion)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `samplePeriod` | `const float` | Sample period in seconds. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(ahrs := input_ahrs; samplePeriod := input_samplePeriod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `settings` | `const FusionAhrsSettings * const` | Settings. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

Sets the settings.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsSetSettings(ahrs := input_ahrs; settings := input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsSkipStartup(ahrs := input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `gyroscope` | `const FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const FusionVector` | Accelerometer in g. |
| `magnetometer` | `const FusionVector` | Magnetometer in any calibrated units. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsUpdate(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer; magnetometer := input_magnetometer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `gyroscope` | `const FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const FusionVector` | Accelerometer in g. |
| `heading` | `const float` | Heading in degrees. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer; heading := input_heading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ahrs` | `FusionAhrs * const` | AHRS structure. |
| `gyroscope` | `const FusionVector` | Gyroscope in degrees per second. |
| `accelerometer` | `const FusionVector` | Accelerometer in g. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

Updates the AHRS algorithm using the gyroscope and accelerometer.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(ahrs := input_ahrs; gyroscope := input_gyroscope; accelerometer := input_accelerometer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `const float` | Value. |

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

**Result:** Arc sine of the value.

**Call shape:**

```lm2
sensor\fusion\FusionArcSin(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bias` | `const FusionBias * const` | Bias structure. |

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

Returns the gyroscope offset.

**Result:** Gyroscope offset in degrees per second.

**Call shape:**

```lm2
sensor\fusion\FusionBiasGetOffset(bias := input_bias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bias` | `FusionBias * const` | Bias structure. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

Initialises the bias structure.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionBiasInitialise(bias := input_bias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bias` | `FusionBias * const` | Bias structure. |
| `offset` | `const FusionVector` | Gyroscope offset in degrees per second. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

Sets the gyroscope offset.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionBiasSetOffset(bias := input_bias; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bias` | `FusionBias * const` | Bias structure. |
| `settings` | `const FusionBiasSettings * const` | Settings. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

Sets the settings.

**Native result:** `void`.

**Call shape:**

```lm2
sensor\fusion\FusionBiasSetSettings(bias := input_bias; settings := input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bias` | `FusionBias * const` | Bias structure. |
| `gyroscope` | `FusionVector` | Gyroscope in degrees per second. |

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

**Result:** Offset-corrected gyroscope in degrees per second.

**Call shape:**

```lm2
sensor\fusion\FusionBiasUpdate(bias := input_bias; gyroscope := input_gyroscope)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `accelerometer` | `const FusionVector` | Accelerometer in any calibrated units. |
| `magnetometer` | `const FusionVector` | Magnetometer in any calibrated units. |
| `convention` | `const FusionConvention` | Earth axes convention. |

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

Calculates magnetic heading.

**Result:** Magnetic heading in degrees.

**Call shape:**

```lm2
sensor\fusion\FusionCompass(accelerometer := input_accelerometer; magnetometer := input_magnetometer; convention := input_convention)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `convention` | `const FusionConvention` | Earth axes convention. |

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

Returns a string representation of the earth axes convention.

**Result:** String representation of the earth axes convention.

**Call shape:**

```lm2
sensor\fusion\FusionConventionToString(convention := input_convention)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `degrees` | `const float` | Degrees. |

```c
static FUSION_INLINE float FusionDegreesToRadians ( const float degrees )
```

Converts degrees to radians.

**Result:** Radians.

**LMX example:**

```lm2
sensor\fusion\FusionDegreesToRadians(180.0)
```

Source-grounded example from the component help. Expected result: 3.141592653589793. Execution: NOT_RUN.

**Call shape:**

```lm2
sensor\fusion\FusionDegreesToRadians(degrees := input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `const float` | Operand. |

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

**Result:** Reciprocal of the square root of x.

**Call shape:**

```lm2
sensor\fusion\FusionFastInverseSqrt(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `const FusionMatrix` | Matrix. |
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

Returns the multiplication of a matrix and a vector: M * v.

**Result:** Multiplication of a matrix and a vector.

**Call shape:**

```lm2
sensor\fusion\FusionMatrixMultiply(m := input_m; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `m` | `const FusionMatrix` | Matrix. |
| `s` | `const float` | Scalar. |

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

Returns a scaled matrix.

**Result:** Scaled matrix.

**Call shape:**

```lm2
sensor\fusion\FusionMatrixScale(m := input_m; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uncalibrated` | `const FusionVector` | Uncalibrated gyroscope or accelerometer. |
| `misalignment` | `const FusionMatrix` | Misalignment matrix. |
| `sensitivity` | `const FusionVector` | Sensitivity. |
| `offset` | `const FusionVector` | Offset. |

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

Gyroscope and accelerometer sensor model.

**Result:** Calibrated gyroscope or accelerometer.

**Call shape:**

```lm2
sensor\fusion\FusionModelInertial(uncalibrated := input_uncalibrated; misalignment := input_misalignment; sensitivity := input_sensitivity; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uncalibrated` | `const FusionVector` | Uncalibrated magnetometer. |
| `softIronMatrix` | `const FusionMatrix` | Soft-iron matrix. |
| `hardIronOffset` | `const FusionVector` | Hard-iron offset. |

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

Magnetometer sensor model.

**Result:** Calibrated magnetometer.

**Call shape:**

```lm2
sensor\fusion\FusionModelMagnetic(uncalibrated := input_uncalibrated; softIronMatrix := input_softIronMatrix; hardIronOffset := input_hardIronOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionQuaternion` | Quaternion a. |
| `b` | `const FusionQuaternion` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the sum of two quaternions.

**Result:** Sum of two quaternions.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionAdd(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionQuaternion` | Quaternion a. |
| `b` | `const FusionQuaternion` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the Hadamard (element-wise) product.

**Result:** Hadamard (element-wise) product.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionHadamard(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

Returns the quaternion norm.

**Result:** Quaternion norm.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionNorm(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

Returns the quaternion norm squared.

**Result:** Quaternion norm squared.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionNormSquared(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

Returns the normalised quaternion.

**Result:** Normalised quaternion.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionNormalise(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionQuaternion` | Quaternion a. |
| `b` | `const FusionQuaternion` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the quaternion product: a * b.

**Result:** Quaternion product.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionProduct(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |
| `s` | `const float` | Scalar. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

Returns a scaled quaternion.

**Result:** Scaled quaternion.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionScale(q := input_q; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

Returns the sum of the elements.

**Result:** Sum of the elements.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionSum(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

Converts a quaternion to Euler angles.

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168.

**Result:** Euler angles.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionToEuler(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

Converts a quaternion to a rotation matrix.

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168. The matrix is the transpose of that shown in the book.

**Result:** Rotation matrix.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionToMatrix(q := input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `const FusionQuaternion` | Quaternion. |
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

**Result:** Quaternion-vector product.

**Call shape:**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(q := input_q; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `radians` | `const float` | Radians. |

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

Converts radians to degrees.

**Result:** Degrees.

**Call shape:**

```lm2
sensor\fusion\FusionRadiansToDegrees(radians := input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sensor` | `const FusionVector` | Sensor. |
| `alignment` | `const FusionRemapAlignment` | Alignment. |

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

Remaps the sensor axes to the body frame.

**Result:** Sensor remapped to the body frame.

**Call shape:**

```lm2
sensor\fusion\FusionRemap(sensor := input_sensor; alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alignment` | `const FusionRemapAlignment` | Alignment. |

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

Returns a string representation of the alignment.

**Result:** String representation of the alignment.

**Call shape:**

```lm2
sensor\fusion\FusionRemapAlignmentToString(alignment := input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

Returns the sum of two vectors.

**Result:** Sum of two vectors.

**Call shape:**

```lm2
sensor\fusion\FusionVectorAdd(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

Returns the cross product: a cross b.

**Result:** Cross product.

**Call shape:**

```lm2
sensor\fusion\FusionVectorCross(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

Returns the dot product.

**Result:** Dot product.

**Call shape:**

```lm2
sensor\fusion\FusionVectorDot(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

Returns true if the vectors are equal.

**Result:** True if the vectors are equal.

**Call shape:**

```lm2
sensor\fusion\FusionVectorEqual(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

Returns the Hadamard (element-wise) product.

**Result:** Hadamard (element-wise) product.

**Call shape:**

```lm2
sensor\fusion\FusionVectorHadamard(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

Returns true if the vector is zero.

**Result:** True if the vector is zero.

**Call shape:**

```lm2
sensor\fusion\FusionVectorIsZero(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

Returns the vector magnitude.

**Result:** Vector magnitude.

**Call shape:**

```lm2
sensor\fusion\FusionVectorNorm(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

Returns the vector magnitude squared.

**Result:** Vector magnitude squared.

**Call shape:**

```lm2
sensor\fusion\FusionVectorNormSquared(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

Returns the normalised vector.

**Result:** Normalised vector.

**Call shape:**

```lm2
sensor\fusion\FusionVectorNormalise(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |
| `s` | `const float` | Scalar. |

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

Returns a scaled vector.

**Result:** Scaled vector.

**Call shape:**

```lm2
sensor\fusion\FusionVectorScale(v := input_v; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const FusionVector` | Vector a. |
| `b` | `const FusionVector` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

Returns the subtraction of two vectors: a - b.

**Result:** Subtraction of two vectors.

**Call shape:**

```lm2
sensor\fusion\FusionVectorSubtract(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v` | `const FusionVector` | Vector. |

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

Returns the sum of the elements.

**Result:** Sum of the elements.

**Call shape:**

```lm2
sensor\fusion\FusionVectorSum(v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)
