# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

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

- `sensor\SDL_CloseSensor` — Close a sensor previously opened with SDL_OpenSensor().
- `sensor\SDL_GetSensorData` — Get the current state of an opened sensor.
- `sensor\SDL_GetSensorFromID`
- `sensor\SDL_GetSensorID` — Get the instance ID of a sensor.
- `sensor\SDL_GetSensorName` — Get the implementation dependent name of a sensor.
- `sensor\SDL_GetSensorNameForID` — Get the implementation dependent name of a sensor.
- `sensor\SDL_GetSensorNonPortableType` — Get the platform dependent type of a sensor.
- `sensor\SDL_GetSensorNonPortableTypeForID` — Get the platform dependent type of a sensor.
- `sensor\SDL_GetSensorProperties` — Get the properties associated with a sensor.
- `sensor\SDL_GetSensorType` — Get the type of a sensor.
- `sensor\SDL_GetSensorTypeForID` — Get the type of a sensor.
- `sensor\SDL_GetSensors` — Get a list of currently connected sensors.
- `sensor\SDL_OpenSensor` — Open a sensor for use.
- `sensor\SDL_UpdateSensors` — Update the current state of the open sensors.

<a id="purpose-fusion"></a>
## Sensor fusion and orientation estimation

AHRS state persists between measurements. After an update, obtain the orientation quaternion and derived quantities; separate variants work without a magnetometer or with a supplied heading.

- `sensor\FusionAhrsGetEarthAcceleration`
- `sensor\FusionAhrsGetFlags`
- `sensor\FusionAhrsGetGravity`
- `sensor\FusionAhrsGetInternalStates`
- `sensor\FusionAhrsGetLinearAcceleration`
- `sensor\FusionAhrsGetQuaternion`
- `sensor\FusionAhrsInitialise`
- `sensor\FusionAhrsRestart`
- `sensor\FusionAhrsSetHeading`
- `sensor\FusionAhrsSetQuaternion`
- `sensor\FusionAhrsSetSamplePeriod`
- `sensor\FusionAhrsSetSettings`
- `sensor\FusionAhrsSkipStartup`
- `sensor\FusionAhrsUpdate`
- `sensor\FusionAhrsUpdateExternalHeading`
- `sensor\FusionAhrsUpdateNoMagnetometer`
- `sensor\FusionBiasGetOffset`
- `sensor\FusionBiasInitialise`
- `sensor\FusionBiasSetOffset`
- `sensor\FusionBiasSetSettings`
- `sensor\FusionBiasUpdate`
- `sensor\FusionCompass`
- `sensor\FusionModelInertial` — Gyroscope and accelerometer sensor model.
- `sensor\FusionModelMagnetic`

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

- `sensor\FusionArcSin` — Returns the arc sine of a value.
- `sensor\FusionDegreesToRadians` — Converts degrees to radians.
- `sensor\FusionFastInverseSqrt` — Calculates the reciprocal of the square root.
- `sensor\FusionMatrixMultiply` — Returns the multiplication of a matrix and a vector: M * v.
- `sensor\FusionMatrixScale` — Returns a scaled matrix.
- `sensor\FusionQuaternionAdd` — Returns the sum of two quaternions.
- `sensor\FusionQuaternionHadamard` — Returns the Hadamard (element-wise) product.
- `sensor\FusionQuaternionNorm` — Returns the quaternion norm.
- `sensor\FusionQuaternionNormSquared` — Returns the quaternion norm squared.
- `sensor\FusionQuaternionNormalise` — Returns the normalised quaternion.
- `sensor\FusionQuaternionProduct` — Returns the quaternion product: a * b.
- `sensor\FusionQuaternionScale` — Returns a scaled quaternion.
- `sensor\FusionQuaternionSum` — Returns the sum of the elements.
- `sensor\FusionQuaternionToEuler` — Converts a quaternion to Euler angles.
- `sensor\FusionQuaternionToMatrix` — Converts a quaternion to a rotation matrix.
- `sensor\FusionQuaternionVectorProduct` — Returns the quaternion-vector product: q * v.
- `sensor\FusionRadiansToDegrees` — Converts radians to degrees.
- `sensor\FusionVectorAdd` — Returns the sum of two vectors.
- `sensor\FusionVectorCross` — Returns the cross product: a cross b.
- `sensor\FusionVectorDot` — Returns the dot product.
- `sensor\FusionVectorEqual` — Returns true if the vectors are equal.
- `sensor\FusionVectorHadamard` — Returns the Hadamard (element-wise) product.
- `sensor\FusionVectorIsZero` — Returns true if the vector is zero.
- `sensor\FusionVectorNorm` — Returns the vector magnitude.
- `sensor\FusionVectorNormSquared` — Returns the vector magnitude squared.
- `sensor\FusionVectorNormalise` — Returns the normalised vector.
- `sensor\FusionVectorScale` — Returns a scaled vector.
- `sensor\FusionVectorSubtract` — Returns the subtraction of two vectors: a - b.
- `sensor\FusionVectorSum` — Returns the sum of the elements.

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

- `sensor\FusionConventionToString`
- `sensor\FusionRemap` — Remaps the sensor axes to the body frame.
- `sensor\FusionRemapAlignmentToString`

[All operator groups](../operators.en.md)
