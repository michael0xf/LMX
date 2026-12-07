# control_extra:fusion — method reference

Pinned source version: `snapshot a8d7224f36a0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_42ea576fdd179681"></a>
## `FusionAhrsGetEarthAcceleration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )
```

Returns the earth acceleration.

**Result:** Earth acceleration in g.

**Call shape [`FusionAhrsGetEarthAcceleration`](../sensor.lm2#L81):**

```lm2
sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)


<a id="method-capi_8e43735e0344f0a3"></a>
## `FusionAhrsGetFlags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )
```

Returns the flags.

**Result:** Flags.

**Call shape [`FusionAhrsGetFlags`](../sensor.lm2#L48):**

```lm2
sensor\fusion\FusionAhrsGetFlags(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)


<a id="method-capi_be1318cb7cc1a833"></a>
## `FusionAhrsGetGravity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )
```

Returns the direction of gravity.

**Result:** Direction of gravity as a unit vector.

**Call shape [`FusionAhrsGetGravity`](../sensor.lm2#L88):**

```lm2
sensor\fusion\FusionAhrsGetGravity(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)


<a id="method-capi_31623832b395a578"></a>
## `FusionAhrsGetInternalStates`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )
```

Returns the internal states.

**Result:** Internal states.

**Call shape [`FusionAhrsGetInternalStates`](../sensor.lm2#L59):**

```lm2
sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)


<a id="method-capi_3271a64aea65db7a"></a>
## `FusionAhrsGetLinearAcceleration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )
```

Returns the linear acceleration.

**Result:** Linear acceleration in g.

**Call shape [`FusionAhrsGetLinearAcceleration`](../sensor.lm2#L95):**

```lm2
sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)


<a id="method-capi_5e37f6e3b0ff843b"></a>
## `FusionAhrsGetQuaternion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_readonly_FusionAhrs_const_965ee85089` | AHRS structure. |

```c
FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )
```

Returns the quaternion.

**Result:** Quaternion.

**Call shape [`FusionAhrsGetQuaternion`](../sensor.lm2#L70):**

```lm2
sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)


<a id="method-capi_c67c71481b79fcca"></a>
## `FusionAhrsInitialise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |

```c
void FusionAhrsInitialise ( FusionAhrs * const ahrs )
```

Initialises the AHRS structure.

**Native result:** `void`.

**Call shape [`FusionAhrsInitialise`](../sensor.lm2#L13):**

```lm2
sensor\fusion\FusionAhrsInitialise(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)


<a id="method-capi_7ff3f79cec07aebb"></a>
## `FusionAhrsRestart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |

```c
void FusionAhrsRestart ( FusionAhrs * const ahrs )
```

Restarts the AHRS algorithm.

**Native result:** `void`.

**Call shape [`FusionAhrsRestart`](../sensor.lm2#L19):**

```lm2
sensor\fusion\FusionAhrsRestart(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)


<a id="method-capi_f5c7bea81bbc53e6"></a>
## `FusionAhrsSetHeading`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `heading` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Heading in degrees. |

```c
void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )
```

Sets the heading.

**Native result:** `void`.

**Call shape [`FusionAhrsSetHeading`](../sensor.lm2#L446):**

```lm2
sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)


<a id="method-capi_9fa27daae68e38bf"></a>
## `FusionAhrsSetQuaternion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `quaternion` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )
```

Sets the quaternion.

**Native result:** `void`.

**Call shape [`FusionAhrsSetQuaternion`](../sensor.lm2#L470):**

```lm2
sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)


<a id="method-capi_e44944b8c962200d"></a>
## `FusionAhrsSetSamplePeriod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `samplePeriod` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Sample period in seconds. |

```c
void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )
```

Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

**Native result:** `void`.

**Call shape [`FusionAhrsSetSamplePeriod`](../sensor.lm2#L458):**

```lm2
sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)


<a id="method-capi_59fca9fc6c8a3e2f"></a>
## `FusionAhrsSetSettings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `settings` | `c.lmx_control_extra_fusion_readonly_FusionAhrsSettings_const_71a079b46e` | Settings. |

```c
void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )
```

Sets the settings.

**Native result:** `void`.

**Call shape [`FusionAhrsSetSettings`](../sensor.lm2#L388):**

```lm2
sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)


<a id="method-capi_78a42c12935d4572"></a>
## `FusionAhrsSkipStartup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |

```c
void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )
```

Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

**Native result:** `void`.

**Call shape [`FusionAhrsSkipStartup`](../sensor.lm2#L26):**

```lm2
sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)


<a id="method-capi_1cd9124b3ec908f2"></a>
## `FusionAhrsUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Gyroscope in degrees per second. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Accelerometer in g. |
| `magnetometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Magnetometer in any calibrated units. |

```c
void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )
```

Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

**Native result:** `void`.

**Call shape [`FusionAhrsUpdate`](../sensor.lm2#L404):**

```lm2
sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)


<a id="method-capi_8c2330c4add6a873"></a>
## `FusionAhrsUpdateExternalHeading`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Gyroscope in degrees per second. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Accelerometer in g. |
| `heading` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Heading in degrees. |

```c
void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )
```

Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

**Native result:** `void`.

**Call shape [`FusionAhrsUpdateExternalHeading`](../sensor.lm2#L420):**

```lm2
sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)


<a id="method-capi_54055d5cdb39db85"></a>
## `FusionAhrsUpdateNoMagnetometer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ahrs` | `c.lmx_control_extra_fusion_FusionAhrs_const_54b6221583` | AHRS structure. |
| `gyroscope` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Gyroscope in degrees per second. |
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Accelerometer in g. |

```c
void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )
```

Updates the AHRS algorithm using the gyroscope and accelerometer.

**Native result:** `void`.

**Call shape [`FusionAhrsUpdateNoMagnetometer`](../sensor.lm2#L434):**

```lm2
sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)


<a id="method-capi_b18000eeb1985988"></a>
## `FusionArcSin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Value. |

```c
static FUSION_INLINE float FusionArcSin ( const float value )
```

Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

**Result:** Arc sine of the value.

**Call shape [`FusionArcSin`](../sensor.lm2#L364):**

```lm2
sensor\fusion\FusionArcSin(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)


<a id="method-capi_be0112f7c0cc6633"></a>
## `FusionBiasGetOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_readonly_FusionBias_const_16c3129931` | Bias structure. |

```c
FusionVector FusionBiasGetOffset ( const FusionBias * const bias )
```

Returns the gyroscope offset.

**Result:** Gyroscope offset in degrees per second.

**Call shape [`FusionBiasGetOffset`](../sensor.lm2#L107):**

```lm2
sensor\fusion\FusionBiasGetOffset(input_bias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)


<a id="method-capi_34fbc5f6932b6c23"></a>
## `FusionBiasInitialise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | Bias structure. |

```c
void FusionBiasInitialise ( FusionBias * const bias )
```

Initialises the bias structure.

**Native result:** `void`.

**Call shape [`FusionBiasInitialise`](../sensor.lm2#L36):**

```lm2
sensor\fusion\FusionBiasInitialise(input_bias)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)


<a id="method-capi_9162f777b693ce80"></a>
## `FusionBiasSetOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | Bias structure. |
| `offset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Gyroscope offset in degrees per second. |

```c
void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )
```

Sets the gyroscope offset.

**Native result:** `void`.

**Call shape [`FusionBiasSetOffset`](../sensor.lm2#L497):**

```lm2
sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)


<a id="method-capi_dbfb7945985828c5"></a>
## `FusionBiasSetSettings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | Bias structure. |
| `settings` | `c.lmx_control_extra_fusion_readonly_FusionBiasSettings_const_959e74f37f` | Settings. |

```c
void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )
```

Sets the settings.

**Native result:** `void`.

**Call shape [`FusionBiasSetSettings`](../sensor.lm2#L509):**

```lm2
sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)


<a id="method-capi_59c9f5d3e31cdfd0"></a>
## `FusionBiasUpdate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bias` | `c.lmx_control_extra_fusion_FusionBias_const_e1b145b95d` | Bias structure. |
| `gyroscope` | `c.FusionVector` | Gyroscope in degrees per second. |

```c
FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )
```

Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

**Result:** Offset-corrected gyroscope in degrees per second.

**Call shape [`FusionBiasUpdate`](../sensor.lm2#L485):**

```lm2
sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)


<a id="method-capi_6a728d8d6d52e9bc"></a>
## `FusionCompass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `accelerometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Accelerometer in any calibrated units. |
| `magnetometer` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Magnetometer in any calibrated units. |
| `convention` | `c.lmx_control_extra_fusion_readonly_FusionConvention_8cea8f7d8a` | Earth axes convention. |

```c
float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )
```

Calculates magnetic heading.

**Result:** Magnetic heading in degrees.

**Call shape [`FusionCompass`](../sensor.lm2#L643):**

```lm2
sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)


<a id="method-capi_05764c99e17b0f39"></a>
## `FusionConventionToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convention` | `c.lmx_control_extra_fusion_readonly_FusionConvention_8cea8f7d8a` | Earth axes convention. |

```c
const char * FusionConventionToString ( const FusionConvention convention )
```

Returns a string representation of the earth axes convention.

**Result:** String representation of the earth axes convention.

**Call shape [`FusionConventionToString`](../sensor.lm2#L119):**

```lm2
sensor\fusion\FusionConventionToString(input_convention)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)


<a id="method-capi_dfee8ba25a523c7d"></a>
## `FusionDegreesToRadians`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `degrees` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Degrees. |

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

**Call shape [`FusionDegreesToRadians`](../sensor.lm2#L342):**

```lm2
sensor\fusion\FusionDegreesToRadians(input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)


<a id="method-capi_ec8de1bb8135359f"></a>
## `FusionFastInverseSqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Operand. |

```c
static FUSION_INLINE float FusionFastInverseSqrt ( const float x )
```

Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

**Result:** Reciprocal of the square root of x.

**Call shape [`FusionFastInverseSqrt`](../sensor.lm2#L376):**

```lm2
sensor\fusion\FusionFastInverseSqrt(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)


<a id="method-capi_759132bf635fd23f"></a>
## `FusionMatrixMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Matrix. |
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )
```

Returns the multiplication of a matrix and a vector: M * v.

**Result:** Multiplication of a matrix and a vector.

**Call shape [`FusionMatrixMultiply`](../sensor.lm2#L523):**

```lm2
sensor\fusion\FusionMatrixMultiply(input_m input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)


<a id="method-capi_4d7830d7412f265f"></a>
## `FusionMatrixScale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Matrix. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Scalar. |

```c
static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )
```

Returns a scaled matrix.

**Result:** Scaled matrix.

**Call shape [`FusionMatrixScale`](../sensor.lm2#L537):**

```lm2
sensor\fusion\FusionMatrixScale(input_m input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)


<a id="method-capi_aa61c5d1e387690f"></a>
## `FusionModelInertial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uncalibrated` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Uncalibrated gyroscope or accelerometer. |
| `misalignment` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Misalignment matrix. |
| `sensitivity` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Sensitivity. |
| `offset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Offset. |

```c
static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )
```

Gyroscope and accelerometer sensor model.

**Result:** Calibrated gyroscope or accelerometer.

**Call shape [`FusionModelInertial`](../sensor.lm2#L599):**

```lm2
sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)


<a id="method-capi_4771c47c4edbc4f7"></a>
## `FusionModelMagnetic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uncalibrated` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Uncalibrated magnetometer. |
| `softIronMatrix` | `c.lmx_control_extra_fusion_readonly_FusionMatrix_ad41c37e6a` | Soft-iron matrix. |
| `hardIronOffset` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Hard-iron offset. |

```c
static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )
```

Magnetometer sensor model.

**Result:** Calibrated magnetometer.

**Call shape [`FusionModelMagnetic`](../sensor.lm2#L581):**

```lm2
sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)


<a id="method-capi_b4c472f1e46a1b36"></a>
## `FusionQuaternionAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the sum of two quaternions.

**Result:** Sum of two quaternions.

**Call shape [`FusionQuaternionAdd`](../sensor.lm2#L133):**

```lm2
sensor\fusion\FusionQuaternionAdd(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)


<a id="method-capi_72c8501d62a919ac"></a>
## `FusionQuaternionHadamard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the Hadamard (element-wise) product.

**Result:** Hadamard (element-wise) product.

**Call shape [`FusionQuaternionHadamard`](../sensor.lm2#L141):**

```lm2
sensor\fusion\FusionQuaternionHadamard(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)


<a id="method-capi_201b67b38aa81548"></a>
## `FusionQuaternionNorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )
```

Returns the quaternion norm.

**Result:** Quaternion norm.

**Call shape [`FusionQuaternionNorm`](../sensor.lm2#L193):**

```lm2
sensor\fusion\FusionQuaternionNorm(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)


<a id="method-capi_75befd6da64c69ed"></a>
## `FusionQuaternionNormSquared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )
```

Returns the quaternion norm squared.

**Result:** Quaternion norm squared.

**Call shape [`FusionQuaternionNormSquared`](../sensor.lm2#L200):**

```lm2
sensor\fusion\FusionQuaternionNormSquared(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)


<a id="method-capi_57cacfb8e74f78b1"></a>
## `FusionQuaternionNormalise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )
```

Returns the normalised quaternion.

**Result:** Normalised quaternion.

**Call shape [`FusionQuaternionNormalise`](../sensor.lm2#L182):**

```lm2
sensor\fusion\FusionQuaternionNormalise(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)


<a id="method-capi_6ae9c3e734513099"></a>
## `FusionQuaternionProduct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion b. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )
```

Returns the quaternion product: a * b.

**Result:** Quaternion product.

**Call shape [`FusionQuaternionProduct`](../sensor.lm2#L149):**

```lm2
sensor\fusion\FusionQuaternionProduct(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)


<a id="method-capi_9555842eeb11ffbf"></a>
## `FusionQuaternionScale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Scalar. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )
```

Returns a scaled quaternion.

**Result:** Scaled quaternion.

**Call shape [`FusionQuaternionScale`](../sensor.lm2#L565):**

```lm2
sensor\fusion\FusionQuaternionScale(input_q input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)


<a id="method-capi_2cf6f6c42310e9ac"></a>
## `FusionQuaternionSum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )
```

Returns the sum of the elements.

**Result:** Sum of the elements.

**Call shape [`FusionQuaternionSum`](../sensor.lm2#L207):**

```lm2
sensor\fusion\FusionQuaternionSum(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)


<a id="method-capi_03c4e193bdcaf6ff"></a>
## `FusionQuaternionToEuler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )
```

Converts a quaternion to Euler angles.

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168.

**Result:** Euler angles.

**Call shape [`FusionQuaternionToEuler`](../sensor.lm2#L160):**

```lm2
sensor\fusion\FusionQuaternionToEuler(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)


<a id="method-capi_e0e0ed3c0b0faf65"></a>
## `FusionQuaternionToMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |

```c
static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )
```

Converts a quaternion to a rotation matrix.

Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
Page 168. The matrix is the transpose of that shown in the book.

**Result:** Rotation matrix.

**Call shape [`FusionQuaternionToMatrix`](../sensor.lm2#L171):**

```lm2
sensor\fusion\FusionQuaternionToMatrix(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)


<a id="method-capi_be35048c3fefb59e"></a>
## `FusionQuaternionVectorProduct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_fusion_readonly_FusionQuaternion_7b04eec882` | Quaternion. |
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )
```

Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

**Result:** Quaternion-vector product.

**Call shape [`FusionQuaternionVectorProduct`](../sensor.lm2#L551):**

```lm2
sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)


<a id="method-capi_35c7a1c25d1d4f6d"></a>
## `FusionRadiansToDegrees`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Radians. |

```c
static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )
```

Converts radians to degrees.

**Result:** Degrees.

**Call shape [`FusionRadiansToDegrees`](../sensor.lm2#L353):**

```lm2
sensor\fusion\FusionRadiansToDegrees(input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)


<a id="method-capi_2f13d24f58d1e3fa"></a>
## `FusionRemap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sensor` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Sensor. |
| `alignment` | `c.lmx_control_extra_fusion_readonly_FusionRemapAlignment_2e8f06ea98` | Alignment. |

```c
static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )
```

Remaps the sensor axes to the body frame.

**Result:** Sensor remapped to the body frame.

**Call shape [`FusionRemap`](../sensor.lm2#L613):**

```lm2
sensor\fusion\FusionRemap(input_sensor input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)


<a id="method-capi_6b842cf432c65c1e"></a>
## `FusionRemapAlignmentToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alignment` | `c.lmx_control_extra_fusion_readonly_FusionRemapAlignment_2e8f06ea98` | Alignment. |

```c
const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )
```

Returns a string representation of the alignment.

**Result:** String representation of the alignment.

**Call shape [`FusionRemapAlignmentToString`](../sensor.lm2#L219):**

```lm2
sensor\fusion\FusionRemapAlignmentToString(input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)


<a id="method-capi_c7ea014fad2437f9"></a>
## `FusionVectorAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )
```

Returns the sum of two vectors.

**Result:** Sum of two vectors.

**Call shape [`FusionVectorAdd`](../sensor.lm2#L233):**

```lm2
sensor\fusion\FusionVectorAdd(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)


<a id="method-capi_7889087a92396a4d"></a>
## `FusionVectorCross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )
```

Returns the cross product: a cross b.

**Result:** Cross product.

**Call shape [`FusionVectorCross`](../sensor.lm2#L241):**

```lm2
sensor\fusion\FusionVectorCross(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)


<a id="method-capi_b6b28cbf2b9567e5"></a>
## `FusionVectorDot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )
```

Returns the dot product.

**Result:** Dot product.

**Call shape [`FusionVectorDot`](../sensor.lm2#L283):**

```lm2
sensor\fusion\FusionVectorDot(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)


<a id="method-capi_44f740c921eef6bc"></a>
## `FusionVectorEqual`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )
```

Returns true if the vectors are equal.

**Result:** True if the vectors are equal.

**Call shape [`FusionVectorEqual`](../sensor.lm2#L270):**

```lm2
sensor\fusion\FusionVectorEqual(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)


<a id="method-capi_20d9d586701c5734"></a>
## `FusionVectorHadamard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )
```

Returns the Hadamard (element-wise) product.

**Result:** Hadamard (element-wise) product.

**Call shape [`FusionVectorHadamard`](../sensor.lm2#L249):**

```lm2
sensor\fusion\FusionVectorHadamard(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)


<a id="method-capi_dae2363464d74ddf"></a>
## `FusionVectorIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )
```

Returns true if the vector is zero.

**Result:** True if the vector is zero.

**Call shape [`FusionVectorIsZero`](../sensor.lm2#L305):**

```lm2
sensor\fusion\FusionVectorIsZero(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)


<a id="method-capi_a9bea39014c06d51"></a>
## `FusionVectorNorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )
```

Returns the vector magnitude.

**Result:** Vector magnitude.

**Call shape [`FusionVectorNorm`](../sensor.lm2#L316):**

```lm2
sensor\fusion\FusionVectorNorm(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)


<a id="method-capi_a94df8d27e4f179c"></a>
## `FusionVectorNormSquared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )
```

Returns the vector magnitude squared.

**Result:** Vector magnitude squared.

**Call shape [`FusionVectorNormSquared`](../sensor.lm2#L323):**

```lm2
sensor\fusion\FusionVectorNormSquared(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)


<a id="method-capi_0b84d7006acb1d6e"></a>
## `FusionVectorNormalise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )
```

Returns the normalised vector.

**Result:** Normalised vector.

**Call shape [`FusionVectorNormalise`](../sensor.lm2#L294):**

```lm2
sensor\fusion\FusionVectorNormalise(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)


<a id="method-capi_be8af8241c0f719e"></a>
## `FusionVectorScale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |
| `s` | `c.lmx_control_extra_fusion_readonly_float_b970c677c6` | Scalar. |

```c
static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )
```

Returns a scaled vector.

**Result:** Scaled vector.

**Call shape [`FusionVectorScale`](../sensor.lm2#L627):**

```lm2
sensor\fusion\FusionVectorScale(input_v input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)


<a id="method-capi_76a3850b6af6b646"></a>
## `FusionVectorSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector a. |
| `b` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector b. |

```c
static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )
```

Returns the subtraction of two vectors: a - b.

**Result:** Subtraction of two vectors.

**Call shape [`FusionVectorSubtract`](../sensor.lm2#L257):**

```lm2
sensor\fusion\FusionVectorSubtract(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)


<a id="method-capi_c46b4c0d52f40eed"></a>
## `FusionVectorSum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `c.lmx_control_extra_fusion_readonly_FusionVector_eb8ddb6cc5` | Vector. |

```c
static FUSION_INLINE float FusionVectorSum ( const FusionVector v )
```

Returns the sum of the elements.

**Result:** Sum of the elements.

**Call shape [`FusionVectorSum`](../sensor.lm2#L330):**

```lm2
sensor\fusion\FusionVectorSum(input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)
