# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `sensor`.

Open a sensor and obtain measurements before passing them to an orientation estimator with a time step. Fusion uses angular velocity in degrees per second and acceleration in `g`; settings select the coordinate convention.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L5) | Inertial-sensor orientation estimation and vector/quaternion math. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L915) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`sensor\CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1095)

  Close a sensor previously opened with SDL_OpenSensor().

  **Call shape [`SDL_CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1095):**

  ```lm2
  sensor\sdl\CloseSensor(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-495)

  Source: [SDL_sensor.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L492) · [SDL_sensor.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6550226b781facf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseSensor](https://wiki.libsdl.org/SDL3/SDL_CloseSensor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1021)

  Get the current state of an opened sensor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L1021):**

  ```lm2
  sensor\sdl\GetSensorData(input_sensor input_data input_num_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-478)

  Source: [SDL_sensor.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L475) · [SDL_sensor.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35fbd87682928b01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorData](https://wiki.libsdl.org/SDL3/SDL_GetSensorData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L988)

  Return the SDL_Sensor associated with an instance ID.

  **Result:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L988):**

  ```lm2
  sensor\sdl\GetSensorFromID(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-368)

  Source: [SDL_sensor.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L365) · [SDL_sensor.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_950165937fc50292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorFromID](https://wiki.libsdl.org/SDL3/SDL_GetSensorFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1053)

  Get the instance ID of a sensor.

  **Result:** the sensor instance ID, or 0 on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L1053):**

  ```lm2
  sensor\sdl\GetSensorID(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-460)

  Source: [SDL_sensor.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L457) · [SDL_sensor.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17c09194c9795fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorID](https://wiki.libsdl.org/SDL3/SDL_GetSensorID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1075)

  Get the implementation dependent name of a sensor.

  **Result:** the sensor name or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1075):**

  ```lm2
  sensor\sdl\GetSensorName(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-406)

  Source: [SDL_sensor.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L403) · [SDL_sensor.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a8f8ae1dc5b9b3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorName](https://wiki.libsdl.org/SDL3/SDL_GetSensorName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L966)

  Get the implementation dependent name of a sensor.

  **Result:** the sensor name, or NULL if `instance_id` is not valid.

  **Call shape [`SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L966):**

  ```lm2
  sensor\sdl\GetSensorNameForID(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-245)

  Source: [SDL_sensor.c:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L242) · [SDL_sensor.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8966b99c8352ffa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorNameForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1086)

  Get the platform dependent type of a sensor.

  **Result:** the sensor platform dependent type, or -1 if `sensor` is NULL.

  **Call shape [`SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1086):**

  ```lm2
  sensor\sdl\GetSensorNonPortableType(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-442)

  Source: [SDL_sensor.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L439) · [SDL_sensor.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b5a7a1707768e01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorNonPortableType](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L977)

  Get the platform dependent type of a sensor.

  **Result:** the sensor platform dependent type, or -1 if `instance_id` is not
  valid.

  **Call shape [`SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L977):**

  ```lm2
  sensor\sdl\GetSensorNonPortableTypeForID(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-275)

  Source: [SDL_sensor.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L186) · [SDL_sensor.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79f4dfc052322398).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorNonPortableTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorNonPortableTypeForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1042)

  Get the properties associated with a sensor.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L1042):**

  ```lm2
  sensor\sdl\GetSensorProperties(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-385)

  Source: [SDL_sensor.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L221) · [SDL_sensor.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f36eeb82a091742d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorProperties](https://wiki.libsdl.org/SDL3/SDL_GetSensorProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1064)

  Get the type of a sensor.

  **Result:** the SDL_SensorType type, or `SDL_SENSOR_INVALID` if `sensor` is
  NULL.

  **Call shape [`SDL_GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1064):**

  ```lm2
  sensor\sdl\GetSensorType(input_sensor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-424)

  Source: [SDL_sensor.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L421) · [SDL_sensor.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc37b95b3eb3c10d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorType](https://wiki.libsdl.org/SDL3/SDL_GetSensorType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L955)

  Get the type of a sensor.

  **Result:** the SDL_SensorType, or `SDL_SENSOR_INVALID` if `instance_id` is
  not valid.

  **Call shape [`SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L955):**

  ```lm2
  sensor\sdl\GetSensorTypeForID(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-260)

  Source: [SDL_sensor.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L173) · [SDL_sensor.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f401ece934abd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensorTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetSensorTypeForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1108)

  Get a list of currently connected sensors.

  **Result:** a 0 terminated array of sensor instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1108):**

  ```lm2
  sensor\sdl\GetSensors(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-177)

  Source: [SDL_sensor.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L148) · [SDL_sensor.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b052d524ffee5cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSensors](https://wiki.libsdl.org/SDL3/SDL_GetSensors) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L995)

  Open a sensor for use.

  **Result:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L995):**

  ```lm2
  sensor\sdl\OpenSensor(input_instance_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_sensor.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-297)

  Source: [SDL_sensor.c:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/sensor/SDL_sensor.c#L290) · [SDL_sensor.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1136487c5b20fe1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenSensor](https://wiki.libsdl.org/SDL3/SDL_OpenSensor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`sensor\UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1030)

  Update the current state of the open sensors.

  **Call shape [`SDL_UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1030):**

  ```lm2
  sensor\sdl\UpdateSensors()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_sensor.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-602)

  Source: [SDL_sensor.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L299) · [SDL_sensor.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_sensor.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffc005f58b07d64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateSensors](https://wiki.libsdl.org/SDL3/SDL_UpdateSensors) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`sensor\FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L181)

  Returns the earth acceleration.

  **Result:** Earth acceleration in g.

  **Call shape [`FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L181):**

  ```lm2
  sensor\fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-511)

  Source: [FusionAhrs.c:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L506) · [FusionAhrs.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_42ea576fdd179681).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetEarthAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L127)

- [`sensor\FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L148)

  Returns the flags.

  **Result:** Flags.

  **Call shape [`FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L148):**

  ```lm2
  sensor\fusion\FusionAhrsGetFlags(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-558)

  Source: [FusionAhrs.c:553](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L553) · [FusionAhrs.h:131](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8e43735e0344f0a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetFlags](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L131)

- [`sensor\FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L188)

  Returns the direction of gravity.

  **Result:** Direction of gravity as a unit vector.

  **Call shape [`FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L188):**

  ```lm2
  sensor\fusion\FusionAhrsGetGravity(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-493)

  Source: [FusionAhrs.c:488](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L488) · [FusionAhrs.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be1318cb7cc1a833).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetGravity](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L123)

- [`sensor\FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L159)

  Returns the internal states.

  **Result:** Internal states.

  **Call shape [`FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L159):**

  ```lm2
  sensor\fusion\FusionAhrsGetInternalStates(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-541)

  Source: [FusionAhrs.c:536](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L536) · [FusionAhrs.h:129](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_31623832b395a578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetInternalStates](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L129)

- [`sensor\FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L195)

  Returns the linear acceleration.

  **Result:** Linear acceleration in g.

  **Call shape [`FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L195):**

  ```lm2
  sensor\fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-502)

  Source: [FusionAhrs.c:497](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L497) · [FusionAhrs.h:125](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_3271a64aea65db7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetLinearAcceleration](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L125)

- [`sensor\FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L170)

  Returns the quaternion.

  **Result:** Quaternion.

  **Call shape [`FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L170):**

  ```lm2
  sensor\fusion\FusionAhrsGetQuaternion(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-475)

  Source: [FusionAhrs.c:470](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L470) · [FusionAhrs.h:119](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_5e37f6e3b0ff843b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsGetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L119)

- [`sensor\FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L43)

  Initialises the AHRS structure.

  **Call shape [`FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L43):**

  ```lm2
  sensor\fusion\FusionAhrsInitialise(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-69)

  Source: [FusionAhrs.c:65](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L65) · [FusionAhrs.h:103](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c67c71481b79fcca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L103)

- [`sensor\FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L49)

  Restarts the AHRS algorithm.

  **Call shape [`FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L49):**

  ```lm2
  sensor\fusion\FusionAhrsRestart(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-117)

  Source: [FusionAhrs.c:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L113) · [FusionAhrs.h:109](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7ff3f79cec07aebb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsRestart](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L109)

- [`sensor\FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L628)

  Sets the heading.

  **Call shape [`FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L628):**

  ```lm2
  sensor\fusion\FusionAhrsSetHeading(input_ahrs input_heading)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-573)

  Source: [FusionAhrs.c:568](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L568) · [FusionAhrs.h:133](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_f5c7bea81bbc53e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsSetHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L133)

- [`sensor\FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L570)

  Sets the quaternion.

  **Call shape [`FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L570):**

  ```lm2
  sensor\fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-484)

  Source: [FusionAhrs.c:479](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L479) · [FusionAhrs.h:121](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9fa27daae68e38bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsSetQuaternion](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L121)

- [`sensor\FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L640)

  Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

  **Call shape [`FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L640):**

  ```lm2
  sensor\fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-109)

  Source: [FusionAhrs.c:102](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L102) · [FusionAhrs.h:107](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e44944b8c962200d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsSetSamplePeriod](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L107)

- [`sensor\FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L558)

  Sets the settings.

  **Call shape [`FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L558):**

  ```lm2
  sensor\fusion\FusionAhrsSetSettings(input_ahrs input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-79)

  Source: [FusionAhrs.c:74](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L74) · [FusionAhrs.h:105](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59fca9fc6c8a3e2f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L105)

- [`sensor\FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L56)

  Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

  **Call shape [`FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L56):**

  ```lm2
  sensor\fusion\FusionAhrsSkipStartup(input_ahrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-142)

  Source: [FusionAhrs.c:137](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L137) · [FusionAhrs.h:111](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_78a42c12935d4572).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsSkipStartup](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L111)

- [`sensor\FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L600)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

  **Call shape [`FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L600):**

  ```lm2
  sensor\fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-155)

  Source: [FusionAhrs.c:147](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L147) · [FusionAhrs.h:113](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_1cd9124b3ec908f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L113)

- [`sensor\FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L616)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

  **Call shape [`FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L616):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-450)

  Source: [FusionAhrs.c:442](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L442) · [FusionAhrs.h:117](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8c2330c4add6a873).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsUpdateExternalHeading](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L117)

- [`sensor\FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L584)

  Updates the AHRS algorithm using the gyroscope and accelerometer.

  **Call shape [`FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L584):**

  ```lm2
  sensor\fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionAhrs.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-433)

  Source: [FusionAhrs.c:427](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.c#L427) · [FusionAhrs.h:115](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_54055d5cdb39db85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionAhrsUpdateNoMagnetometer](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionAhrs.h#L115)

- [`sensor\FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227)

  Returns the gyroscope offset.

  **Result:** Gyroscope offset in degrees per second.

  **Call shape [`FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227):**

  ```lm2
  sensor\fusion\FusionBiasGetOffset(input_bias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionBias.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-90)

  Source: [FusionBias.c:85](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L85) · [FusionBias.h:53](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be0112f7c0cc6633).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionBiasGetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L53)

- [`sensor\FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L76)

  Initialises the bias structure.

  **Call shape [`FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L76):**

  ```lm2
  sensor\fusion\FusionBiasInitialise(input_bias)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionBias.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-37)

  Source: [FusionBias.c:33](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L33) · [FusionBias.h:47](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_34fbc5f6932b6c23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionBiasInitialise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L47)

- [`sensor\FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L679)

  Sets the gyroscope offset.

  **Call shape [`FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L679):**

  ```lm2
  sensor\fusion\FusionBiasSetOffset(input_bias input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionBias.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-99)

  Source: [FusionBias.c:94](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L94) · [FusionBias.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9162f777b693ce80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionBiasSetOffset](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L55)

- [`sensor\FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L667)

  Sets the settings.

  **Call shape [`FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L667):**

  ```lm2
  sensor\fusion\FusionBiasSetSettings(input_bias input_settings)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionBias.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-48)

  Source: [FusionBias.c:43](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L43) · [FusionBias.h:49](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dbfb7945985828c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionBiasSetSettings](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L49)

- [`sensor\FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L655)

  Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

  **Result:** Offset-corrected gyroscope in degrees per second.

  **Call shape [`FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L655):**

  ```lm2
  sensor\fusion\FusionBiasUpdate(input_bias input_gyroscope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionBias.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-62)

  Source: [FusionBias.c:54](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.c#L54) · [FusionBias.h:51](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59c9f5d3e31cdfd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionBiasUpdate](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionBias.h#L51)

- [`sensor\FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L799)

  Calculates magnetic heading.

  **Result:** Magnetic heading in degrees.

  **Call shape [`FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L799):**

  ```lm2
  sensor\fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionCompass.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=en#line-23)

  Source: [FusionCompass.c:16](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.c#L16) · [FusionCompass.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionCompass.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6a728d8d6d52e9bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L769)

  Gyroscope and accelerometer sensor model.

  **Result:** Calibrated gyroscope or accelerometer.

  **Call shape [`FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L769):**

  ```lm2
  sensor\fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-27)

  Source: [FusionModel.h:19](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L19) · [FusionModel.h:27](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_aa61c5d1e387690f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L751)

  Magnetometer sensor model.

  **Result:** Calibrated magnetometer.

  **Call shape [`FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L751):**

  ```lm2
  sensor\fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-38)

  Source: [FusionModel.h:31](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L31) · [FusionModel.h:38](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionModel.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4771c47c4edbc4f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Three-component vectors, quaternions and 3 × 3 matrices in Fusion types. |
| `s`, `value`, `x` | Scalar multiplier or numeric-operation input. |
| `degrees`, `radians` | Angle in degrees/radians for explicit unit conversion. |

- [`sensor\FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L534)

  Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

  **Result:** Arc sine of the value.

  **Call shape [`FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L534):**

  ```lm2
  sensor\fusion\FusionArcSin(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145)

  Source: [FusionMath.h:139](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L139) · [FusionMath.h:145](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b18000eeb1985988).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionArcSin](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L145)

- [`sensor\FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L512)

  Converts degrees to radians.

  **Result:** Radians.

  **LMX example:**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(180.0)
  ```

  Source-grounded example from the component help. Expected result: 3.141592653589793. Execution: NOT_RUN.

  **Call shape [`FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L512):**

  ```lm2
  sensor\fusion\FusionDegreesToRadians(input_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123)

  Source: [FusionMath.h:118](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L118) · [FusionMath.h:123](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dfee8ba25a523c7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionDegreesToRadians](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L123)

- [`sensor\FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L546)

  Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

  **Result:** Reciprocal of the square root of x.

  **Call shape [`FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L546):**

  ```lm2
  sensor\fusion\FusionFastInverseSqrt(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166)

  Source: [FusionMath.h:160](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L160) · [FusionMath.h:166](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_ec8de1bb8135359f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionFastInverseSqrt](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L166)

- [`sensor\FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L693)

  Returns the multiplication of a matrix and a vector: M * v.

  **Result:** Multiplication of a matrix and a vector.

  **Call shape [`FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L693):**

  ```lm2
  sensor\fusion\FusionMatrixMultiply(input_m input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512)

  Source: [FusionMath.h:506](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L506) · [FusionMath.h:512](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_759132bf635fd23f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionMatrixMultiply](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L512)

- [`sensor\FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L707)

  Returns a scaled matrix.

  **Result:** Scaled matrix.

  **Call shape [`FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L707):**

  ```lm2
  sensor\fusion\FusionMatrixScale(input_m input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489)

  Source: [FusionMath.h:483](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L483) · [FusionMath.h:489](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4d7830d7412f265f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionMatrixScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L489)

- [`sensor\FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L283)

  Returns the sum of two quaternions.

  **Result:** Sum of two quaternions.

  **Call shape [`FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L283):**

  ```lm2
  sensor\fusion\FusionQuaternionAdd(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347)

  Source: [FusionMath.h:341](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L341) · [FusionMath.h:347](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b4c472f1e46a1b36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L347)

- [`sensor\FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L291)

  Returns the Hadamard (element-wise) product.

  **Result:** Hadamard (element-wise) product.

  **Call shape [`FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L291):**

  ```lm2
  sensor\fusion\FusionQuaternionHadamard(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392)

  Source: [FusionMath.h:386](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L386) · [FusionMath.h:392](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_72c8501d62a919ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L392)

- [`sensor\FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L343)

  Returns the quaternion norm.

  **Result:** Quaternion norm.

  **Call shape [`FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L343):**

  ```lm2
  sensor\fusion\FusionQuaternionNorm(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463)

  Source: [FusionMath.h:458](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L458) · [FusionMath.h:463](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_201b67b38aa81548).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L463)

- [`sensor\FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L350)

  Returns the quaternion norm squared.

  **Result:** Quaternion norm squared.

  **Call shape [`FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L350):**

  ```lm2
  sensor\fusion\FusionQuaternionNormSquared(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454)

  Source: [FusionMath.h:449](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L449) · [FusionMath.h:454](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_75befd6da64c69ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L454)

- [`sensor\FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L332)

  Returns the normalised quaternion.

  **Result:** Normalised quaternion.

  **Call shape [`FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L332):**

  ```lm2
  sensor\fusion\FusionQuaternionNormalise(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472)

  Source: [FusionMath.h:467](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L467) · [FusionMath.h:472](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_57cacfb8e74f78b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L472)

- [`sensor\FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L299)

  Returns the quaternion product: a * b.

  **Result:** Quaternion product.

  **Call shape [`FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L299):**

  ```lm2
  sensor\fusion\FusionQuaternionProduct(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410)

  Source: [FusionMath.h:404](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L404) · [FusionMath.h:410](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6ae9c3e734513099).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L410)

- [`sensor\FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L735)

  Returns a scaled quaternion.

  **Result:** Scaled quaternion.

  **Call shape [`FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L735):**

  ```lm2
  sensor\fusion\FusionQuaternionScale(input_q input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365)

  Source: [FusionMath.h:359](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L359) · [FusionMath.h:365](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9555842eeb11ffbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L365)

- [`sensor\FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L357)

  Returns the sum of the elements.

  **Result:** Sum of the elements.

  **Call shape [`FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L357):**

  ```lm2
  sensor\fusion\FusionQuaternionSum(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382)

  Source: [FusionMath.h:377](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L377) · [FusionMath.h:382](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2cf6f6c42310e9ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L382)

- [`sensor\FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L310)

  Converts a quaternion to Euler angles.

  **Result:** Euler angles.

  **Call shape [`FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L310):**

  ```lm2
  sensor\fusion\FusionQuaternionToEuler(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571)

  Source: [FusionMath.h:562](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L562) · [FusionMath.h:571](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_03c4e193bdcaf6ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionToEuler](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L571)

- [`sensor\FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L321)

  Converts a quaternion to a rotation matrix.

  **Result:** Rotation matrix.

  **Call shape [`FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L321):**

  ```lm2
  sensor\fusion\FusionQuaternionToMatrix(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539)

  Source: [FusionMath.h:530](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L530) · [FusionMath.h:539](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e0e0ed3c0b0faf65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionToMatrix](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L539)

- [`sensor\FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L721)

  Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

  **Result:** Quaternion-vector product.

  **Call shape [`FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L721):**

  ```lm2
  sensor\fusion\FusionQuaternionVectorProduct(input_q input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433)

  Source: [FusionMath.h:426](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L426) · [FusionMath.h:433](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be35048c3fefb59e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionQuaternionVectorProduct](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L433)

- [`sensor\FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L523)

  Converts radians to degrees.

  **Result:** Degrees.

  **Call shape [`FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L523):**

  ```lm2
  sensor\fusion\FusionRadiansToDegrees(input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132)

  Source: [FusionMath.h:127](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L127) · [FusionMath.h:132](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_35c7a1c25d1d4f6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionRadiansToDegrees](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L132)

- [`sensor\FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L403)

  Returns the sum of two vectors.

  **Result:** Sum of two vectors.

  **Call shape [`FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L403):**

  ```lm2
  sensor\fusion\FusionVectorAdd(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209)

  Source: [FusionMath.h:203](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L203) · [FusionMath.h:209](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c7ea014fad2437f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorAdd](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L209)

- [`sensor\FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L411)

  Returns the cross product: a cross b.

  **Result:** Cross product.

  **Call shape [`FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L411):**

  ```lm2
  sensor\fusion\FusionVectorCross(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286)

  Source: [FusionMath.h:280](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L280) · [FusionMath.h:286](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7889087a92396a4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorCross](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L286)

- [`sensor\FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L440)

  Returns the dot product.

  **Result:** Dot product.

  **Call shape [`FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L440):**

  ```lm2
  sensor\fusion\FusionVectorDot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303)

  Source: [FusionMath.h:297](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L297) · [FusionMath.h:303](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b6b28cbf2b9567e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorDot](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L303)

- [`sensor\FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L453)

  Returns true if the vectors are equal.

  **Result:** True if the vectors are equal.

  **Call shape [`FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L453):**

  ```lm2
  sensor\fusion\FusionVectorEqual(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197)

  Source: [FusionMath.h:191](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L191) · [FusionMath.h:197](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_44f740c921eef6bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorEqual](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L197)

- [`sensor\FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L419)

  Returns the Hadamard (element-wise) product.

  **Result:** Hadamard (element-wise) product.

  **Call shape [`FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L419):**

  ```lm2
  sensor\fusion\FusionVectorHadamard(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269)

  Source: [FusionMath.h:263](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L263) · [FusionMath.h:269](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_20d9d586701c5734).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorHadamard](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L269)

- [`sensor\FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L500)

  Returns true if the vector is zero.

  **Result:** True if the vector is zero.

  **Call shape [`FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L500):**

  ```lm2
  sensor\fusion\FusionVectorIsZero(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187)

  Source: [FusionMath.h:182](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L182) · [FusionMath.h:187](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dae2363464d74ddf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorIsZero](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L187)

- [`sensor\FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L475)

  Returns the vector magnitude.

  **Result:** Vector magnitude.

  **Call shape [`FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L475):**

  ```lm2
  sensor\fusion\FusionVectorNorm(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321)

  Source: [FusionMath.h:316](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L316) · [FusionMath.h:321](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a9bea39014c06d51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorNorm](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L321)

- [`sensor\FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L482)

  Returns the vector magnitude squared.

  **Result:** Vector magnitude squared.

  **Call shape [`FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L482):**

  ```lm2
  sensor\fusion\FusionVectorNormSquared(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312)

  Source: [FusionMath.h:307](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L307) · [FusionMath.h:312](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a94df8d27e4f179c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorNormSquared](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L312)

- [`sensor\FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L464)

  Returns the normalised vector.

  **Result:** Normalised vector.

  **Call shape [`FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L464):**

  ```lm2
  sensor\fusion\FusionVectorNormalise(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330)

  Source: [FusionMath.h:325](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L325) · [FusionMath.h:330](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_0b84d7006acb1d6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorNormalise](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L330)

- [`sensor\FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L813)

  Returns a scaled vector.

  **Result:** Scaled vector.

  **Call shape [`FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L813):**

  ```lm2
  sensor\fusion\FusionVectorScale(input_v input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243)

  Source: [FusionMath.h:237](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L237) · [FusionMath.h:243](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be8af8241c0f719e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorScale](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L243)

- [`sensor\FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L427)

  Returns the subtraction of two vectors: a - b.

  **Result:** Subtraction of two vectors.

  **Call shape [`FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L427):**

  ```lm2
  sensor\fusion\FusionVectorSubtract(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226)

  Source: [FusionMath.h:220](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L220) · [FusionMath.h:226](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_76a3850b6af6b646).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorSubtract](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L226)

- [`sensor\FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L489)

  Returns the sum of the elements.

  **Result:** Sum of the elements.

  **Call shape [`FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L489):**

  ```lm2
  sensor\fusion\FusionVectorSum(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259)

  Source: [FusionMath.h:254](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L254) · [FusionMath.h:259](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c46b4c0d52f40eed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion: FusionVectorSum](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionMath.h#L259)

<a id="example-capi_dfee8ba25a523c7d"></a>
### Example: `sensor\FusionDegreesToRadians`

Convert 180 degrees to radians.

```lm2
Examples:
    usage:
        const_float: degrees 180.0
        return: float
        run:
            return: sensor\FusionDegreesToRadians(degrees)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_control_extra_fusion\Examples\usage\run()
```

The check expects the native result: `3.141592653589793 ± 0.000001`.

[LMX example](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L54)

Test execution status: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Options and events

| Arguments | Meaning and use |
| --- | --- |
| `alignment`, `convention` | Sensor axis permutation/directions and coordinate convention; `ToString` functions return their names. |
| `sensor` | Three-component Fusion measurement vector; `FusionRemap` returns it with the selected axis permutation and signs. |

- [`sensor\FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L249)

  Returns a string representation of the earth axes convention.

  **Result:** String representation of the earth axes convention.

  **Call shape [`FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L249):**

  ```lm2
  sensor\fusion\FusionConventionToString(input_convention)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionConvention.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=en#line-20)

  Source: [FusionConvention.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.c#L15) · [FusionConvention.h:26](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionConvention.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_05764c99e17b0f39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L783)

  Remaps the sensor axes to the body frame.

  **Result:** Sensor remapped to the body frame.

  **Call shape [`FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L783):**

  ```lm2
  sensor\fusion\FusionRemap(input_sensor input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-66)

  Source: [FusionRemap.h:60](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L60) · [FusionRemap.h:66](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2f13d24f58d1e3fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

- [`sensor\FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L379)

  Returns a string representation of the alignment.

  **Result:** String representation of the alignment.

  **Call shape [`FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L379):**

  ```lm2
  sensor\fusion\FusionRemapAlignmentToString(input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [FusionRemap.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=en#line-20)

  Source: [FusionRemap.c:15](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.c#L15) · [FusionRemap.h:55](https://github.com/xioTechnologies/Fusion/blob/a8d7224f36a0ec82345ef49a3db50e65f8d3bab8/Fusion/FusionRemap.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6b842cf432c65c1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sensor fusion](https://en.wikipedia.org/wiki/Sensor_fusion) · [Wikipedia: Sensor](https://en.wikipedia.org/wiki/Sensor) · [Repository: fusion](https://github.com/xioTechnologies/Fusion)

[All operator groups](../operators.en.md)
