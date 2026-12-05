# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `sensor`.

Open a sensor and obtain measurements before passing them to an orientation estimator with a time step. Fusion uses angular velocity in degrees per second and acceleration in `g`; settings select the coordinate convention.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L5) | Inertial-sensor orientation estimation and vector/quaternion math. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L912) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L972) — Close a sensor previously opened with SDL_OpenSensor().
- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L920) — Get the current state of an opened sensor.
- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L931)
- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L977) — Get the instance ID of a sensor.
- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L982) — Get the implementation dependent name of a sensor.
- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L936) — Get the implementation dependent name of a sensor.
- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L987) — Get the platform dependent type of a sensor.
- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L941) — Get the platform dependent type of a sensor.
- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L992) — Get the properties associated with a sensor.
- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L997) — Get the type of a sensor.
- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L946) — Get the type of a sensor.
- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L962) — Get a list of currently connected sensors.
- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L951) — Open a sensor for use.
- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1005) — Update the current state of the open sensors.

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L350)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L355)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L360)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L365)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L370)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L375)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L380)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L385)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L46)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L69)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L57)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L401)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L390)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L119)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L105)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L132)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L411)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L416)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L91)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L427)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L80)
- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L196)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L297) — Gyroscope and accelerometer sensor model.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L309)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Three-component vectors, quaternions and 3 × 3 matrices in Fusion types. |
| `s`, `value`, `x` | Scalar multiplier or numeric-operation input. |
| `degrees`, `radians` | Angle in degrees/radians for explicit unit conversion. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L449) — Returns the arc sine of a value.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L437) — Converts degrees to radians.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L455) — Calculates the reciprocal of the square root.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L227) — Returns the multiplication of a matrix and a vector: M * v.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L12) — Returns a scaled matrix.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L144) — Returns the sum of two quaternions.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L149) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L237) — Returns the quaternion norm.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L242) — Returns the quaternion norm squared.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L247) — Returns the normalised quaternion.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L154) — Returns the quaternion product: a * b.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L23) — Returns a scaled quaternion.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L252) — Returns the sum of the elements.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L257) — Converts a quaternion to Euler angles.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L262) — Converts a quaternion to a rotation matrix.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L273) — Returns the quaternion-vector product: q * v.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L443) — Converts radians to degrees.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L159) — Returns the sum of two vectors.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L164) — Returns the cross product: a cross b.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L169) — Returns the dot product.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L174) — Returns true if the vectors are equal.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L179) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L319) — Returns true if the vector is zero.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L324) — Returns the vector magnitude.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L329) — Returns the vector magnitude squared.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L334) — Returns the normalised vector.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L34) — Returns a scaled vector.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L184) — Returns the subtraction of two vectors: a - b.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L339) — Returns the sum of the elements.

<a id="example-capi_dfee8ba25a523c7d"></a>
### Example: `sensor\FusionDegreesToRadians`

Convert 180 degrees to radians.

```lmx
Examples:
    usage:
        float: degrees 180.0
        return: float
        run:
            return: sensor\FusionDegreesToRadians(degrees := degrees)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_control_extra_fusion\Examples\usage\run(180.0)
```

Results in order: `3.141592653589793`. Tolerance: `0.000001`.


The example check expects: `3.141592653589793`.

[LMX example](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx#L57)


<a id="purpose-configuration"></a>
## Options and events

| Arguments | Meaning and use |
| --- | --- |
| `alignment`, `convention` | Sensor axis permutation/directions and coordinate convention; `ToString` functions return their names. |
| `sensor` | Three-component Fusion measurement vector; `FusionRemap` returns it with the selected axis permutation and signs. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L216)
- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L284) — Remaps the sensor axes to the body frame.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L206)

[All operator groups](../operators.en.md)
