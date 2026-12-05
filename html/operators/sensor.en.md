# Sensors

[All operator groups](../operators.en.md)

Group: `sensor`.

## Libraries

- [fusion](#library-control-extra-fusion)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-control-extra-fusion"></a>
## fusion

Inertial-sensor orientation estimation and vector/quaternion math. State estimators retain their settings; angle helpers operate on plain floats.

[Library help](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/control_extra_fusion.lm3) · [Operation catalog](../../docs/core_catalog/catalog/control_extra_fusion.lmx)

### Example

Convert 180 degrees to radians.

```lmx
Examples:
    usage:
        float: degrees 180.0
        return: float
        run:
            return: C99Direct_capi_dfee8ba25a523c7d\invoke(degrees := degrees)
```

Expected value used by the example check: `3.141592653589793`.

[Example, result check and source references](../../docs/core_catalog/bindings/control_extra_fusion.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `fusion/Fusion/FusionAhrs.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionAhrsGetEarthAcceleration`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L127) | `FusionVector FusionAhrsGetEarthAcceleration ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsGetFlags`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L131) | `FusionAhrsFlags FusionAhrsGetFlags ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsGetGravity`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L123) | `FusionVector FusionAhrsGetGravity ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsGetInternalStates`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L129) | `FusionAhrsInternalStates FusionAhrsGetInternalStates ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsGetLinearAcceleration`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L125) | `FusionVector FusionAhrsGetLinearAcceleration ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsGetQuaternion`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L119) | `FusionQuaternion FusionAhrsGetQuaternion ( const FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsInitialise`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L103) | `void FusionAhrsInitialise ( FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsRestart`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L109) | `void FusionAhrsRestart ( FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsSetHeading`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L133) | `void FusionAhrsSetHeading ( FusionAhrs * const ahrs , const float heading )` |
| [`sensor\FusionAhrsSetQuaternion`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L121) | `void FusionAhrsSetQuaternion ( FusionAhrs * const ahrs , const FusionQuaternion quaternion )` |
| [`sensor\FusionAhrsSetSamplePeriod`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L107) | `void FusionAhrsSetSamplePeriod ( FusionAhrs * const ahrs , const float samplePeriod )` |
| [`sensor\FusionAhrsSetSettings`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L105) | `void FusionAhrsSetSettings ( FusionAhrs * const ahrs , const FusionAhrsSettings * const settings )` |
| [`sensor\FusionAhrsSkipStartup`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L111) | `void FusionAhrsSkipStartup ( FusionAhrs * const ahrs )` |
| [`sensor\FusionAhrsUpdate`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L113) | `void FusionAhrsUpdate ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const FusionVector magnetometer )` |
| [`sensor\FusionAhrsUpdateExternalHeading`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L117) | `void FusionAhrsUpdateExternalHeading ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer , const float heading )` |
| [`sensor\FusionAhrsUpdateNoMagnetometer`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionAhrs.h#L115) | `void FusionAhrsUpdateNoMagnetometer ( FusionAhrs * const ahrs , const FusionVector gyroscope , const FusionVector accelerometer )` |

#### `fusion/Fusion/FusionBias.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionBiasGetOffset`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionBias.h#L53) | `FusionVector FusionBiasGetOffset ( const FusionBias * const bias )` |
| [`sensor\FusionBiasInitialise`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionBias.h#L47) | `void FusionBiasInitialise ( FusionBias * const bias )` |
| [`sensor\FusionBiasSetOffset`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionBias.h#L55) | `void FusionBiasSetOffset ( FusionBias * const bias , const FusionVector offset )` |
| [`sensor\FusionBiasSetSettings`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionBias.h#L49) | `void FusionBiasSetSettings ( FusionBias * const bias , const FusionBiasSettings * const settings )` |
| [`sensor\FusionBiasUpdate`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionBias.h#L51) | `FusionVector FusionBiasUpdate ( FusionBias * const bias , FusionVector gyroscope )` |

#### `fusion/Fusion/FusionCompass.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionCompass`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionCompass.h#L19) | `float FusionCompass ( const FusionVector accelerometer , const FusionVector magnetometer , const FusionConvention convention )` |

#### `fusion/Fusion/FusionConvention.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionConventionToString`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionConvention.h#L26) | `const char * FusionConventionToString ( const FusionConvention convention )` |

#### `fusion/Fusion/FusionMath.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionArcSin`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L145) | Returns the arc sine of a value. `static FUSION_INLINE float FusionArcSin ( const float value )` |
| [`sensor\FusionDegreesToRadians`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L123) | Converts degrees to radians. `static FUSION_INLINE float FusionDegreesToRadians ( const float degrees )` |
| [`sensor\FusionFastInverseSqrt`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L166) | Calculates the reciprocal of the square root. `static FUSION_INLINE float FusionFastInverseSqrt ( const float x )` |
| [`sensor\FusionMatrixMultiply`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L512) | Returns the multiplication of a matrix and a vector: M \* v. `static FUSION_INLINE FusionVector FusionMatrixMultiply ( const FusionMatrix m , const FusionVector v )` |
| [`sensor\FusionMatrixScale`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L489) | Returns a scaled matrix. `static FUSION_INLINE FusionMatrix FusionMatrixScale ( const FusionMatrix m , const float s )` |
| [`sensor\FusionQuaternionAdd`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L347) | Returns the sum of two quaternions. `static FUSION_INLINE FusionQuaternion FusionQuaternionAdd ( const FusionQuaternion a , const FusionQuaternion b )` |
| [`sensor\FusionQuaternionHadamard`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L392) | Returns the Hadamard (element-wise) product. `static FUSION_INLINE FusionQuaternion FusionQuaternionHadamard ( const FusionQuaternion a , const FusionQuaternion b )` |
| [`sensor\FusionQuaternionNorm`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L463) | Returns the quaternion norm. `static FUSION_INLINE float FusionQuaternionNorm ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionNormSquared`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L454) | Returns the quaternion norm squared. `static FUSION_INLINE float FusionQuaternionNormSquared ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionNormalise`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L472) | Returns the normalised quaternion. `static FUSION_INLINE FusionQuaternion FusionQuaternionNormalise ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionProduct`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L410) | Returns the quaternion product: a \* b. `static FUSION_INLINE FusionQuaternion FusionQuaternionProduct ( const FusionQuaternion a , const FusionQuaternion b )` |
| [`sensor\FusionQuaternionScale`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L365) | Returns a scaled quaternion. `static FUSION_INLINE FusionQuaternion FusionQuaternionScale ( const FusionQuaternion q , const float s )` |
| [`sensor\FusionQuaternionSum`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L382) | Returns the sum of the elements. `static FUSION_INLINE float FusionQuaternionSum ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionToEuler`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L571) | Converts a quaternion to Euler angles. `static FUSION_INLINE FusionEuler FusionQuaternionToEuler ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionToMatrix`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L539) | Converts a quaternion to a rotation matrix. `static FUSION_INLINE FusionMatrix FusionQuaternionToMatrix ( const FusionQuaternion q )` |
| [`sensor\FusionQuaternionVectorProduct`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L433) | Returns the quaternion-vector product: q \* v. `static FUSION_INLINE FusionQuaternion FusionQuaternionVectorProduct ( const FusionQuaternion q , const FusionVector v )` |
| [`sensor\FusionRadiansToDegrees`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L132) | Converts radians to degrees. `static FUSION_INLINE float FusionRadiansToDegrees ( const float radians )` |
| [`sensor\FusionVectorAdd`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L209) | Returns the sum of two vectors. `static FUSION_INLINE FusionVector FusionVectorAdd ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorCross`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L286) | Returns the cross product: a cross b. `static FUSION_INLINE FusionVector FusionVectorCross ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorDot`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L303) | Returns the dot product. `static FUSION_INLINE float FusionVectorDot ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorEqual`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L197) | Returns true if the vectors are equal. `static FUSION_INLINE bool FusionVectorEqual ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorHadamard`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L269) | Returns the Hadamard (element-wise) product. `static FUSION_INLINE FusionVector FusionVectorHadamard ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorIsZero`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L187) | Returns true if the vector is zero. `static FUSION_INLINE bool FusionVectorIsZero ( const FusionVector v )` |
| [`sensor\FusionVectorNorm`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L321) | Returns the vector magnitude. `static FUSION_INLINE float FusionVectorNorm ( const FusionVector v )` |
| [`sensor\FusionVectorNormSquared`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L312) | Returns the vector magnitude squared. `static FUSION_INLINE float FusionVectorNormSquared ( const FusionVector v )` |
| [`sensor\FusionVectorNormalise`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L330) | Returns the normalised vector. `static FUSION_INLINE FusionVector FusionVectorNormalise ( const FusionVector v )` |
| [`sensor\FusionVectorScale`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L243) | Returns a scaled vector. `static FUSION_INLINE FusionVector FusionVectorScale ( const FusionVector v , const float s )` |
| [`sensor\FusionVectorSubtract`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L226) | Returns the subtraction of two vectors: a - b. `static FUSION_INLINE FusionVector FusionVectorSubtract ( const FusionVector a , const FusionVector b )` |
| [`sensor\FusionVectorSum`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionMath.h#L259) | Returns the sum of the elements. `static FUSION_INLINE float FusionVectorSum ( const FusionVector v )` |

#### `fusion/Fusion/FusionModel.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionModelInertial`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionModel.h#L27) | Gyroscope and accelerometer sensor model. `static FUSION_INLINE FusionVector FusionModelInertial ( const FusionVector uncalibrated , const FusionMatrix misalignment , const FusionVector sensitivity , const FusionVector offset )` |
| [`sensor\FusionModelMagnetic`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionModel.h#L38) | `static FUSION_INLINE FusionVector FusionModelMagnetic ( const FusionVector uncalibrated , const FusionMatrix softIronMatrix , const FusionVector hardIronOffset )` |

#### `fusion/Fusion/FusionRemap.h`

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\FusionRemap`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionRemap.h#L66) | Remaps the sensor axes to the body frame. `static FUSION_INLINE FusionVector FusionRemap ( const FusionVector sensor , const FusionRemapAlignment alignment )` |
| [`sensor\FusionRemapAlignmentToString`](../../third_party/lmx_c99_compact/vendor/fusion/Fusion/FusionRemap.h#L55) | `const char * FusionRemapAlignmentToString ( const FusionRemapAlignment alignment )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`sensor\SDL_CloseSensor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L297) | Close a sensor previously opened with SDL\_OpenSensor(). `extern SDL_DECLSPEC void SDLCALL SDL_CloseSensor ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorData`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L288) | Get the current state of an opened sensor. `extern SDL_DECLSPEC bool SDLCALL SDL_GetSensorData ( SDL_Sensor * sensor , float * data , int num_values )` |
| [`sensor\SDL_GetSensorFromID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L219) | `extern SDL_DECLSPEC SDL_Sensor * SDLCALL SDL_GetSensorFromID ( SDL_SensorID instance_id )` |
| [`sensor\SDL_GetSensorID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L273) | Get the instance ID of a sensor. `extern SDL_DECLSPEC SDL_SensorID SDLCALL SDL_GetSensorID ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorName`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L241) | Get the implementation dependent name of a sensor. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetSensorName ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorNameForID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L171) | Get the implementation dependent name of a sensor. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetSensorNameForID ( SDL_SensorID instance_id )` |
| [`sensor\SDL_GetSensorNonPortableType`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L262) | Get the platform dependent type of a sensor. `extern SDL_DECLSPEC int SDLCALL SDL_GetSensorNonPortableType ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorNonPortableTypeForID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L197) | Get the platform dependent type of a sensor. `extern SDL_DECLSPEC int SDLCALL SDL_GetSensorNonPortableTypeForID ( SDL_SensorID instance_id )` |
| [`sensor\SDL_GetSensorProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L230) | Get the properties associated with a sensor. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_GetSensorProperties ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorType`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L252) | Get the type of a sensor. `extern SDL_DECLSPEC SDL_SensorType SDLCALL SDL_GetSensorType ( SDL_Sensor * sensor )` |
| [`sensor\SDL_GetSensorTypeForID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L184) | Get the type of a sensor. `extern SDL_DECLSPEC SDL_SensorType SDLCALL SDL_GetSensorTypeForID ( SDL_SensorID instance_id )` |
| [`sensor\SDL_GetSensors`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L159) | Get a list of currently connected sensors. `extern SDL_DECLSPEC SDL_SensorID * SDLCALL SDL_GetSensors ( int * count )` |
| [`sensor\SDL_OpenSensor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L208) | Open a sensor for use. `extern SDL_DECLSPEC SDL_Sensor * SDLCALL SDL_OpenSensor ( SDL_SensorID instance_id )` |
| [`sensor\SDL_UpdateSensors`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L310) | Update the current state of the open sensors. `extern SDL_DECLSPEC void SDLCALL SDL_UpdateSensors ( void )` |

[All operator groups](../operators.en.md)
