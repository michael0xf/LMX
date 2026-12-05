# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

Group: `sensor`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_fusion.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_fusion.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Sensor devices and state](#purpose-devices)
- [Sensor fusion and orientation estimation](#purpose-fusion)
- [Vectors, matrices and quaternions](#purpose-math)
- [Options and events](#purpose-configuration)

<a id="purpose-devices"></a>
## Sensor devices and state

- [`sensor\SDL_CloseSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4755) — Close a sensor previously opened with SDL_OpenSensor().
- [`sensor\SDL_GetSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5312) — Get the current state of an opened sensor.
- [`sensor\SDL_GetSensorFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5313)
- [`sensor\SDL_GetSensorID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5314) — Get the instance ID of a sensor.
- [`sensor\SDL_GetSensorName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5315) — Get the implementation dependent name of a sensor.
- [`sensor\SDL_GetSensorNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5316) — Get the implementation dependent name of a sensor.
- [`sensor\SDL_GetSensorNonPortableType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5317) — Get the platform dependent type of a sensor.
- [`sensor\SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5318) — Get the platform dependent type of a sensor.
- [`sensor\SDL_GetSensorProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5319) — Get the properties associated with a sensor.
- [`sensor\SDL_GetSensorType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5320) — Get the type of a sensor.
- [`sensor\SDL_GetSensorTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5321) — Get the type of a sensor.
- [`sensor\SDL_GetSensors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5322) — Get a list of currently connected sensors.
- [`sensor\SDL_OpenSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5655) — Open a sensor for use.
- [`sensor\SDL_UpdateSensors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6114) — Update the current state of the open sensors.

<a id="purpose-fusion"></a>
## Sensor fusion and orientation estimation

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L43)
- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L44)
- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L45)
- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L46)
- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L47)
- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L48)
- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L49)
- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L50)
- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L51)
- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L52)
- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L53)
- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L54)
- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L55)
- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L56)
- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L57)
- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L58)
- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L60)
- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L61)
- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L62)
- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L63)
- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L64)
- [`sensor\FusionCompass`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L65)
- [`sensor\FusionModelInertial`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L71) — Gyroscope and accelerometer sensor model.
- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L72)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

- [`sensor\FusionArcSin`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L59) — Returns the arc sine of a value.
- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L67) — Converts degrees to radians.
- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L68) — Calculates the reciprocal of the square root.
- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L69) — Returns the multiplication of a matrix and a vector: M * v.
- [`sensor\FusionMatrixScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L70) — Returns a scaled matrix.
- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L73) — Returns the sum of two quaternions.
- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L74) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L75) — Returns the quaternion norm.
- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L76) — Returns the quaternion norm squared.
- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L77) — Returns the normalised quaternion.
- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L78) — Returns the quaternion product: a * b.
- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L79) — Returns a scaled quaternion.
- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L80) — Returns the sum of the elements.
- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L81) — Converts a quaternion to Euler angles.
- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L82) — Converts a quaternion to a rotation matrix.
- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L83) — Returns the quaternion-vector product: q * v.
- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L84) — Converts radians to degrees.
- [`sensor\FusionVectorAdd`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L87) — Returns the sum of two vectors.
- [`sensor\FusionVectorCross`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L88) — Returns the cross product: a cross b.
- [`sensor\FusionVectorDot`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L89) — Returns the dot product.
- [`sensor\FusionVectorEqual`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L90) — Returns true if the vectors are equal.
- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L91) — Returns the Hadamard (element-wise) product.
- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L92) — Returns true if the vector is zero.
- [`sensor\FusionVectorNorm`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L93) — Returns the vector magnitude.
- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L94) — Returns the vector magnitude squared.
- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L95) — Returns the normalised vector.
- [`sensor\FusionVectorScale`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L96) — Returns a scaled vector.
- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L97) — Returns the subtraction of two vectors: a - b.
- [`sensor\FusionVectorSum`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L98) — Returns the sum of the elements.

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

The example check expects: `3.141592653589793`.

[Example and result check](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx)

<a id="purpose-configuration"></a>
## Options and events

- [`sensor\FusionConventionToString`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L66)
- [`sensor\FusionRemap`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L85) — Remaps the sensor axes to the body frame.
- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/catalog/control_extra_fusion.lmx#L86)

[All operator groups](../operators.en.md)
