# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `sensor`.

Open a sensor and obtain measurements before passing them to an orientation estimator with a time step. Fusion uses angular velocity in degrees per second and acceleration in `g`; settings select the coordinate convention.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L8) | Inertial-sensor orientation estimation and vector/quaternion math. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L1023) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1260) — Close a sensor previously opened with SDL_OpenSensor().
- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1317) — Get the current state of an opened sensor.
- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L1318)
- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1319) — Get the instance ID of a sensor.
- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1320) — Get the implementation dependent name of a sensor.
- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L1321) — Get the implementation dependent name of a sensor.
- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1322) — Get the platform dependent type of a sensor.
- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L1323) — Get the platform dependent type of a sensor.
- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1324) — Get the properties associated with a sensor.
- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1325) — Get the type of a sensor.
- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L1326) — Get the type of a sensor.
- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1327) — Get a list of currently connected sensors.
- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1328) — Open a sensor for use.
- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1329) — Update the current state of the open sensors.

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L1261)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L1262)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L1263)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L1264)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L1265)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L1266)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L1267)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L1268)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L1269)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L1270)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L1271)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L1272)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L1273)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L1274)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L1275)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L1276)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L1278)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L1279)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L1280)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L1281)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L1282)
- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L1283)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L1289) — Gyroscope and accelerometer sensor model.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L1290)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Three-component vectors, quaternions and 3 × 3 matrices in Fusion types. |
| `s`, `value`, `x` | Scalar multiplier or numeric-operation input. |
| `degrees`, `radians` | Angle in degrees/radians for explicit unit conversion. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L1277) — Returns the arc sine of a value.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L1285) — Converts degrees to radians.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L1286) — Calculates the reciprocal of the square root.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L1287) — Returns the multiplication of a matrix and a vector: M * v.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L1288) — Returns a scaled matrix.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L1291) — Returns the sum of two quaternions.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L1292) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L1293) — Returns the quaternion norm.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L1294) — Returns the quaternion norm squared.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L1295) — Returns the normalised quaternion.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L1296) — Returns the quaternion product: a * b.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L1297) — Returns a scaled quaternion.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L1298) — Returns the sum of the elements.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L1299) — Converts a quaternion to Euler angles.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L1300) — Converts a quaternion to a rotation matrix.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L1301) — Returns the quaternion-vector product: q * v.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L1302) — Converts radians to degrees.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L1305) — Returns the sum of two vectors.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L1306) — Returns the cross product: a cross b.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L1307) — Returns the dot product.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L1308) — Returns true if the vectors are equal.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L1309) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L1310) — Returns true if the vector is zero.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L1311) — Returns the vector magnitude.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L1312) — Returns the vector magnitude squared.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L1313) — Returns the normalised vector.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L1314) — Returns a scaled vector.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L1315) — Returns the subtraction of two vectors: a - b.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L1316) — Returns the sum of the elements.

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

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L1284)
- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L1303) — Remaps the sensor axes to the body frame.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L1304)

[All operator groups](../operators.en.md)
