# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `sensor`.

Open a sensor and obtain measurements before passing them to an orientation estimator with a time step. Fusion uses angular velocity in degrees per second and acceleration in `g`; settings select the coordinate convention.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_fusion.lm3) | Inertial-sensor orientation estimation and vector/quaternion math. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Sensor devices and state](#purpose-devices)
- [Sensor fusion and orientation estimation](#purpose-fusion)
- [Vectors, matrices and quaternions](#purpose-math)
- [Options and events](#purpose-configuration)

<a id="purpose-devices"></a>
## Sensor devices and state

| Arguments | Meaning and use |
| --- | --- |
| `sensor`, `instance_id` | Open SDL sensor or its ID for opening/lookup. |
| `data`, `num_values` | Output float array and its capacity in elements. |
| `count` | Destination for the device count in the returned list. |

- [`sensor\SDL_CloseSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44261) — Close a sensor previously opened with SDL_OpenSensor().
- [`sensor\SDL_GetSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49665) — Get the current state of an opened sensor.
- [`sensor\SDL_GetSensorFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49679)
- [`sensor\SDL_GetSensorID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49691) — Get the instance ID of a sensor.
- [`sensor\SDL_GetSensorName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49703) — Get the implementation dependent name of a sensor.
- [`sensor\SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49715) — Get the implementation dependent name of a sensor.
- [`sensor\SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49727) — Get the platform dependent type of a sensor.
- [`sensor\SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49739) — Get the platform dependent type of a sensor.
- [`sensor\SDL_GetSensorProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49751) — Get the properties associated with a sensor.
- [`sensor\SDL_GetSensorType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49763) — Get the type of a sensor.
- [`sensor\SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49775) — Get the type of a sensor.
- [`sensor\SDL_GetSensors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49787) — Get a list of currently connected sensors.
- [`sensor\SDL_OpenSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52176) — Open a sensor for use.
- [`sensor\SDL_UpdateSensors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41879) — Update the current state of the open sensors.

<a id="purpose-fusion"></a>
## Sensor fusion and orientation estimation

AHRS state persists between measurements. After an update, obtain the orientation quaternion and derived quantities; separate variants work without a magnetometer or with a supplied heading.

| Arguments | Meaning and use |
| --- | --- |
| `ahrs`, `bias`, `settings` | Orientation/gyroscope-bias estimator state and algorithm settings. |
| `gyroscope`, `accelerometer`, `magnetometer` | Three components: gyroscope in °/s, accelerometer in g, magnetometer in consistent calibrated units. |
| `samplePeriod`, `heading`, `quaternion` | Sample period in seconds, heading in degrees and orientation quaternion. |
| `uncalibrated`, `misalignment`, `sensitivity`, `offset`, `softIronMatrix`, `hardIronOffset` | Raw vector and calibration parameters: misalignment/soft-iron matrices, sensitivity and offsets. |
| `convention` | NWU, ENU or NED coordinate convention. |

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L512)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L524)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L536)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L548)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L560)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L572)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L584)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L596)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L608)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L621)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L634)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L647)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L660)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L672)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L687)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L702)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L716)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L728)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L740)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L753)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L766)
- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L779)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L831) — Gyroscope and accelerometer sensor model.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L846)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Three-component vectors, quaternions and 3 × 3 matrices in Fusion types. |
| `s`, `value`, `x` | Scalar multiplier or numeric-operation input. |
| `degrees`, `radians` | Angle in degrees/radians for explicit unit conversion. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L478) — Returns the arc sine of a value.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L486) — Converts degrees to radians.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L494) — Calculates the reciprocal of the square root.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L805) — Returns the multiplication of a matrix and a vector: M * v.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L818) — Returns a scaled matrix.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L860) — Returns the sum of two quaternions.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L873) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L886) — Returns the quaternion norm.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L898) — Returns the quaternion norm squared.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L910) — Returns the normalised quaternion.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L922) — Returns the quaternion product: a * b.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L935) — Returns a scaled quaternion.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L948) — Returns the sum of the elements.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L960) — Converts a quaternion to Euler angles.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L972) — Converts a quaternion to a rotation matrix.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L984) — Returns the quaternion-vector product: q * v.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L502) — Converts radians to degrees.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1022) — Returns the sum of two vectors.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1035) — Returns the cross product: a cross b.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1048) — Returns the dot product.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1061) — Returns true if the vectors are equal.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1074) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1087) — Returns true if the vector is zero.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1099) — Returns the vector magnitude.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1111) — Returns the vector magnitude squared.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1123) — Returns the normalised vector.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1135) — Returns a scaled vector.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1148) — Returns the subtraction of two vectors: a - b.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1161) — Returns the sum of the elements.

<a id="example-capi_dfee8ba25a523c7d"></a>
### Example: `sensor\FusionDegreesToRadians`

Convert 180 degrees to radians.

```lmx
Examples:
    usage:
        float: degrees 180.0
        return: float
        run:
            return: C99Direct_capi_dfee8ba25a523c7d\invoke(degrees := degrees)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_control_extra_fusion\Examples\usage\run(180.0)
```

Results in order: `3.141592653589793`. Tolerance: `0.000001`.


The example check expects: `3.141592653589793`.

[LMX example](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L55)


<a id="purpose-configuration"></a>
## Options and events

| Arguments | Meaning and use |
| --- | --- |
| `alignment`, `convention` | Sensor axis permutation/directions and coordinate convention; `ToString` functions return their names. |
| `sensor` | Three-component Fusion measurement vector; `FusionRemap` returns it with the selected axis permutation and signs. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L793)
- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L997) — Remaps the sensor axes to the body frame.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/control_extra_fusion.lm3#L1010)

[All operator groups](../operators.en.md)
