# Sensors

Sensors — the Fusion and SDL 3 libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `sensor`.

Open a sensor and obtain measurements before passing them to an orientation estimator with a time step. Fusion uses angular velocity in degrees per second and acceleration in `g`; settings select the coordinate convention.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Fusion | [Help](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_fusion.md#example) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L4) | Inertial-sensor orientation estimation and vector/quaternion math. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/sensor.lm2#L855) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`sensor.CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1036)

  Close a sensor previously opened with SDL_OpenSensor().

  **Call shape [`SDL_CloseSensor`](../../docs/core_catalog/bindings/sensor.lm2#L1036):**

  ```lm2
  sensor.sdl\CloseSensor(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Close a sensor previously opened with SDL_OpenSensor()

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-495)

  Source: [SDL_sensor.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-492) · [SDL_sensor.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-290) · [LMX adapter: sensor.lm2:1031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-1031)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6550226b781facf6).

  <a id="reading-method-capi_6550226b781facf6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L962)

  Get the current state of an opened sensor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSensorData`](../../docs/core_catalog/bindings/sensor.lm2#L962):**

  ```lm2
  sensor.sdl\GetSensorData(input_sensor input_data input_num_values)
  ```

  <a id="worked-capi_35fbd87682928b01"></a>
  **LMX example · `SDL_GetSensorData`**

  Read three values from an open accelerometer. The `axes` buffer holds three `float` values.

  ```lm2
  dimensions :int 3
  ready :native_bool sensor.sdl\GetSensorData(accelerometer axes dimensions)
  ```

  On success the buffer contains X, Y and Z readings. If `ready` is false, the buffer cannot be treated as a new measurement.

  <details>
  <summary>Details from the library documentation</summary>

  The number of values and interpretation of the data is sensor dependent.

  Get the current state of this sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-478)

  Source: [SDL_sensor.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-475) · [SDL_sensor.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-275) · [LMX adapter: sensor.lm2:951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-951)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35fbd87682928b01).

  <a id="reading-method-capi_35fbd87682928b01"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L939)

  Return the SDL_Sensor associated with an instance ID.

  **Result:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetSensorFromID`](../../docs/core_catalog/bindings/sensor.lm2#L939):**

  ```lm2
  sensor.sdl\GetSensorFromID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the SDL_Sensor that owns this instance id

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-368)

  Source: [SDL_sensor.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-365) · [SDL_sensor.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-210) · [LMX adapter: sensor.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_950165937fc50292).

  <a id="reading-method-capi_950165937fc50292"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L994)

  Get the instance ID of a sensor.

  **Result:** the sensor instance ID, or 0 on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetSensorID`](../../docs/core_catalog/bindings/sensor.lm2#L994):**

  ```lm2
  sensor.sdl\GetSensorID(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the instance id for this opened sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-460)

  Source: [SDL_sensor.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-457) · [SDL_sensor.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-264) · [LMX adapter: sensor.lm2:987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a17c09194c9795fe).

  <a id="reading-method-capi_a17c09194c9795fe"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1016)

  Get the implementation dependent name of a sensor.

  **Result:** the sensor name or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSensorName`](../../docs/core_catalog/bindings/sensor.lm2#L1016):**

  ```lm2
  sensor.sdl\GetSensorName(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the friendly name of this sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-406)

  Source: [SDL_sensor.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-403) · [SDL_sensor.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-232) · [LMX adapter: sensor.lm2:1009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-1009)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a8f8ae1dc5b9b3f).

  <a id="reading-method-capi_4a8f8ae1dc5b9b3f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L917)

  Get the implementation dependent name of a sensor.

  **Result:** the sensor name, or NULL if `instance_id` is not valid.

  **Call shape [`SDL_GetSensorNameForID`](../../docs/core_catalog/bindings/sensor.lm2#L917):**

  ```lm2
  sensor.sdl\GetSensorNameForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any sensors are opened.

  Get the implementation dependent name of a sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-245)

  Source: [SDL_sensor.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-242) · [SDL_sensor.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-161) · [LMX adapter: sensor.lm2:910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8966b99c8352ffa6).

  <a id="reading-method-capi_8966b99c8352ffa6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1027)

  Get the platform dependent type of a sensor.

  **Result:** the sensor platform dependent type, or -1 if `sensor` is NULL.

  **Call shape [`SDL_GetSensorNonPortableType`](../../docs/core_catalog/bindings/sensor.lm2#L1027):**

  ```lm2
  sensor.sdl\GetSensorNonPortableType(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the platform dependent type of this sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-442)

  Source: [SDL_sensor.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-439) · [SDL_sensor.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-254) · [LMX adapter: sensor.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-1020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b5a7a1707768e01).

  <a id="reading-method-capi_7b5a7a1707768e01"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L928)

  Get the platform dependent type of a sensor.

  **Result:** the sensor platform dependent type, or -1 if `instance_id` is not
  valid.

  **Call shape [`SDL_GetSensorNonPortableTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L928):**

  ```lm2
  sensor.sdl\GetSensorNonPortableTypeForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any sensors are opened.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-275)

  Source: [SDL_sensor.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-186) · [LMX adapter: sensor.lm2:921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-921) · [SDL_sensor.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-197) · [LMX adapter: sensor.lm2:921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79f4dfc052322398).

  <a id="reading-method-capi_79f4dfc052322398"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L983)

  Get the properties associated with a sensor.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetSensorProperties`](../../docs/core_catalog/bindings/sensor.lm2#L983):**

  ```lm2
  sensor.sdl\GetSensorProperties(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-385)

  Source: [SDL_sensor.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-221) · [LMX adapter: sensor.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-976) · [SDL_sensor.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-230) · [LMX adapter: sensor.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f36eeb82a091742d).

  <a id="reading-method-capi_f36eeb82a091742d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1005)

  Get the type of a sensor.

  **Result:** the SDL_SensorType type, or `SDL_SENSOR_INVALID` if `sensor` is
  NULL.

  **Call shape [`SDL_GetSensorType`](../../docs/core_catalog/bindings/sensor.lm2#L1005):**

  ```lm2
  sensor.sdl\GetSensorType(input_sensor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the type of this sensor

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-424)

  Source: [SDL_sensor.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-421) · [SDL_sensor.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-243) · [LMX adapter: sensor.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-998)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc37b95b3eb3c10d).

  <a id="reading-method-capi_cc37b95b3eb3c10d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L906)

  Get the type of a sensor.

  **Result:** the SDL_SensorType, or `SDL_SENSOR_INVALID` if `instance_id` is
  not valid.

  **Call shape [`SDL_GetSensorTypeForID`](../../docs/core_catalog/bindings/sensor.lm2#L906):**

  ```lm2
  sensor.sdl\GetSensorTypeForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any sensors are opened.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-260)

  Source: [SDL_sensor.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-173) · [LMX adapter: sensor.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-899) · [SDL_sensor.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-184) · [LMX adapter: sensor.lm2:899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f401ece934abd5).

  <a id="reading-method-capi_00f401ece934abd5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1049)

  Get a list of currently connected sensors.

  **Result:** a 0 terminated array of sensor instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetSensors`](../../docs/core_catalog/bindings/sensor.lm2#L1049):**

  ```lm2
  sensor.sdl\GetSensors(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-177)

  Source: [SDL_sensor.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-148) · [LMX adapter: sensor.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-1041) · [SDL_sensor.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-159) · [LMX adapter: sensor.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-1041)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b052d524ffee5cf5).

  <a id="reading-method-capi_b052d524ffee5cf5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L946)

  Open a sensor for use.

  **Result:** an SDL_Sensor object or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenSensor`](../../docs/core_catalog/bindings/sensor.lm2#L946):**

  ```lm2
  sensor.sdl\OpenSensor(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open a sensor for use - the index passed as an argument refers to
  the N'th sensor on the system.  This index is the value which will
  identify this sensor in future sensor events.

  This function returns a sensor identifier, or NULL if an error occurred.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-297)

  Source: [SDL_sensor.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-290) · [SDL_sensor.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-199) · [LMX adapter: sensor.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1136487c5b20fe1).

  <a id="reading-method-capi_e1136487c5b20fe1"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`sensor.UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L971)

  Update the current state of the open sensors.

  **Call shape [`SDL_UpdateSensors`](../../docs/core_catalog/bindings/sensor.lm2#L971):**

  ```lm2
  sensor.sdl\UpdateSensors()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is called automatically by the event loop if sensor events are
  enabled.

  This needs to be called from the thread that initialized the sensor
  subsystem.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_sensor.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fsensor%2FSDL_sensor.c&lang=en#line-602)

  Source: [SDL_sensor.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-299) · [LMX adapter: sensor.lm2:966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-966) · [SDL_sensor.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_sensor.h&lang=en#line-310) · [LMX adapter: sensor.lm2:966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffc005f58b07d64).

  <a id="reading-method-capi_dffc005f58b07d64"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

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

- [`sensor.FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L201)

  Returns the earth acceleration.

  **Result:** Earth acceleration in g.

  **Call shape [`FusionAhrsGetEarthAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L201):**

  ```lm2
  sensor.fusion\FusionAhrsGetEarthAcceleration(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-511)

  Source: [FusionAhrs.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-506) · [FusionAhrs.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-127) · [LMX adapter: sensor.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_42ea576fdd179681).

  <a id="reading-method-capi_42ea576fdd179681"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L168)

  Returns the flags.

  **Result:** Flags.

  **Call shape [`FusionAhrsGetFlags`](../../docs/core_catalog/bindings/sensor.lm2#L168):**

  ```lm2
  sensor.fusion\FusionAhrsGetFlags(input_ahrs)
  ```

  <a id="worked-capi_8e43735e0344f0a3"></a>
  **LMX example · `FusionAhrsGetFlags`**

  Collect the inputs of `FusionAhrsGetFlags` in one method description.

  ```lm2
  ReadFusionAhrsGetFlags:
      const: ahrs :@sensor.fusion\FusionAhrs
      return: sensor.fusion\FusionAhrsFlags
      run:
          return: sensor.fusion\FusionAhrsGetFlags(ahrs)
  ```

  Calling `run` yields a `FusionAhrsFlags` value that another method of the same input type can receive.

  **C implementation:** [FusionAhrs.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-558)

  Source: [FusionAhrs.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-553) · [FusionAhrs.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-131) · [LMX adapter: sensor.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8e43735e0344f0a3).

  <a id="reading-method-capi_8e43735e0344f0a3"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L208)

  Returns the direction of gravity.

  **Result:** Direction of gravity as a unit vector.

  **Call shape [`FusionAhrsGetGravity`](../../docs/core_catalog/bindings/sensor.lm2#L208):**

  ```lm2
  sensor.fusion\FusionAhrsGetGravity(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-493)

  Source: [FusionAhrs.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-488) · [FusionAhrs.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-123) · [LMX adapter: sensor.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be1318cb7cc1a833).

  <a id="reading-method-capi_be1318cb7cc1a833"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L179)

  Returns the internal states.

  **Result:** Internal states.

  **Call shape [`FusionAhrsGetInternalStates`](../../docs/core_catalog/bindings/sensor.lm2#L179):**

  ```lm2
  sensor.fusion\FusionAhrsGetInternalStates(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-541)

  Source: [FusionAhrs.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-536) · [FusionAhrs.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-129) · [LMX adapter: sensor.lm2:172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-172)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_31623832b395a578).

  <a id="reading-method-capi_31623832b395a578"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L215)

  Returns the linear acceleration.

  **Result:** Linear acceleration in g.

  **Call shape [`FusionAhrsGetLinearAcceleration`](../../docs/core_catalog/bindings/sensor.lm2#L215):**

  ```lm2
  sensor.fusion\FusionAhrsGetLinearAcceleration(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-502)

  Source: [FusionAhrs.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-497) · [FusionAhrs.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-125) · [LMX adapter: sensor.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_3271a64aea65db7a).

  <a id="reading-method-capi_3271a64aea65db7a"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L190)

  Returns the quaternion.

  **Result:** Quaternion.

  **Call shape [`FusionAhrsGetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L190):**

  ```lm2
  sensor.fusion\FusionAhrsGetQuaternion(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-475)

  Source: [FusionAhrs.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-470) · [FusionAhrs.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-119) · [LMX adapter: sensor.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-183)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_5e37f6e3b0ff843b).

  <a id="reading-method-capi_5e37f6e3b0ff843b"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L133)

  Initialises the AHRS structure.

  **Call shape [`FusionAhrsInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L133):**

  ```lm2
  sensor.fusion\FusionAhrsInitialise(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-69)

  Source: [FusionAhrs.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-65) · [FusionAhrs.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-103) · [LMX adapter: sensor.lm2:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c67c71481b79fcca).

  <a id="reading-method-capi_c67c71481b79fcca"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L139)

  Restarts the AHRS algorithm.

  **Call shape [`FusionAhrsRestart`](../../docs/core_catalog/bindings/sensor.lm2#L139):**

  ```lm2
  sensor.fusion\FusionAhrsRestart(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-117)

  Source: [FusionAhrs.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-113) · [FusionAhrs.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-109) · [LMX adapter: sensor.lm2:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7ff3f79cec07aebb).

  <a id="reading-method-capi_7ff3f79cec07aebb"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L570)

  Sets the heading.

  **Call shape [`FusionAhrsSetHeading`](../../docs/core_catalog/bindings/sensor.lm2#L570):**

  ```lm2
  sensor.fusion\FusionAhrsSetHeading(input_ahrs input_heading)
  ```

  **C implementation:** [FusionAhrs.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-573)

  Source: [FusionAhrs.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-568) · [FusionAhrs.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-133) · [LMX adapter: sensor.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-563)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_f5c7bea81bbc53e6).

  <a id="reading-method-capi_f5c7bea81bbc53e6"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L516)

  Sets the quaternion.

  **Call shape [`FusionAhrsSetQuaternion`](../../docs/core_catalog/bindings/sensor.lm2#L516):**

  ```lm2
  sensor.fusion\FusionAhrsSetQuaternion(input_ahrs input_quaternion)
  ```

  **C implementation:** [FusionAhrs.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-484)

  Source: [FusionAhrs.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-479) · [FusionAhrs.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-121) · [LMX adapter: sensor.lm2:509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-509)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9fa27daae68e38bf).

  <a id="reading-method-capi_9fa27daae68e38bf"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L582)

  Sets the sample period. The sample period must be approximately equal to the current settings. This function is intended to be called before each algorithm update to compensate for gyroscope sample clock errors.

  **Call shape [`FusionAhrsSetSamplePeriod`](../../docs/core_catalog/bindings/sensor.lm2#L582):**

  ```lm2
  sensor.fusion\FusionAhrsSetSamplePeriod(input_ahrs input_samplePeriod)
  ```

  **C implementation:** [FusionAhrs.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-109)

  Source: [FusionAhrs.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-102) · [FusionAhrs.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-107) · [LMX adapter: sensor.lm2:574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-574)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e44944b8c962200d).

  <a id="reading-method-capi_e44944b8c962200d"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L504)

  Sets the settings.

  **Call shape [`FusionAhrsSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L504):**

  ```lm2
  sensor.fusion\FusionAhrsSetSettings(input_ahrs input_settings)
  ```

  **C implementation:** [FusionAhrs.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-79)

  Source: [FusionAhrs.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-74) · [FusionAhrs.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-105) · [LMX adapter: sensor.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-497)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59fca9fc6c8a3e2f).

  <a id="reading-method-capi_59fca9fc6c8a3e2f"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L146)

  Skips startup. This function is intended to be called before the first algorithm update when the initial orientation is already known.

  **Call shape [`FusionAhrsSkipStartup`](../../docs/core_catalog/bindings/sensor.lm2#L146):**

  ```lm2
  sensor.fusion\FusionAhrsSkipStartup(input_ahrs)
  ```

  **C implementation:** [FusionAhrs.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-142)

  Source: [FusionAhrs.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-137) · [FusionAhrs.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-111) · [LMX adapter: sensor.lm2:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_78a42c12935d4572).

  <a id="reading-method-capi_78a42c12935d4572"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L543)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and magnetometer.

  **Call shape [`FusionAhrsUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L543):**

  ```lm2
  sensor.fusion\FusionAhrsUpdate(input_ahrs input_gyroscope input_accelerometer input_magnetometer)
  ```

  **C implementation:** [FusionAhrs.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-155)

  Source: [FusionAhrs.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-147) · [FusionAhrs.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-113) · [LMX adapter: sensor.lm2:534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-534)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_1cd9124b3ec908f2).

  <a id="reading-method-capi_1cd9124b3ec908f2"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L558)

  Updates the AHRS algorithm using the gyroscope, accelerometer, and an external measurement of heading.

  **Call shape [`FusionAhrsUpdateExternalHeading`](../../docs/core_catalog/bindings/sensor.lm2#L558):**

  ```lm2
  sensor.fusion\FusionAhrsUpdateExternalHeading(input_ahrs input_gyroscope input_accelerometer input_heading)
  ```

  **C implementation:** [FusionAhrs.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-450)

  Source: [FusionAhrs.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-442) · [FusionAhrs.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-117) · [LMX adapter: sensor.lm2:548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_8c2330c4add6a873).

  <a id="reading-method-capi_8c2330c4add6a873"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L529)

  Updates the AHRS algorithm using the gyroscope and accelerometer.

  **Call shape [`FusionAhrsUpdateNoMagnetometer`](../../docs/core_catalog/bindings/sensor.lm2#L529):**

  ```lm2
  sensor.fusion\FusionAhrsUpdateNoMagnetometer(input_ahrs input_gyroscope input_accelerometer)
  ```

  **C implementation:** [FusionAhrs.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-433)

  Source: [FusionAhrs.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.c&lang=en#line-427) · [FusionAhrs.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionAhrs.h&lang=en#line-115) · [LMX adapter: sensor.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-521)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_54055d5cdb39db85).

  <a id="reading-method-capi_54055d5cdb39db85"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227)

  Returns the gyroscope offset.

  **Result:** Gyroscope offset in degrees per second.

  **Call shape [`FusionBiasGetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L227):**

  ```lm2
  sensor.fusion\FusionBiasGetOffset(input_bias)
  ```

  **C implementation:** [FusionBias.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-90)

  Source: [FusionBias.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-85) · [FusionBias.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-53) · [LMX adapter: sensor.lm2:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-220)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be0112f7c0cc6633).

  <a id="reading-method-capi_be0112f7c0cc6633"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L156)

  Initialises the bias structure.

  **Call shape [`FusionBiasInitialise`](../../docs/core_catalog/bindings/sensor.lm2#L156):**

  ```lm2
  sensor.fusion\FusionBiasInitialise(input_bias)
  ```

  **C implementation:** [FusionBias.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-37)

  Source: [FusionBias.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-33) · [FusionBias.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-47) · [LMX adapter: sensor.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_34fbc5f6932b6c23).

  <a id="reading-method-capi_34fbc5f6932b6c23"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L621)

  Sets the gyroscope offset.

  **Call shape [`FusionBiasSetOffset`](../../docs/core_catalog/bindings/sensor.lm2#L621):**

  ```lm2
  sensor.fusion\FusionBiasSetOffset(input_bias input_offset)
  ```

  **C implementation:** [FusionBias.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-99)

  Source: [FusionBias.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-94) · [FusionBias.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-55) · [LMX adapter: sensor.lm2:614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-614)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9162f777b693ce80).

  <a id="reading-method-capi_9162f777b693ce80"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L609)

  Sets the settings.

  **Call shape [`FusionBiasSetSettings`](../../docs/core_catalog/bindings/sensor.lm2#L609):**

  ```lm2
  sensor.fusion\FusionBiasSetSettings(input_bias input_settings)
  ```

  **C implementation:** [FusionBias.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-48)

  Source: [FusionBias.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-43) · [FusionBias.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-49) · [LMX adapter: sensor.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-602)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dbfb7945985828c5).

  <a id="reading-method-capi_dbfb7945985828c5"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L597)

  Updates the bias algorithm and returns the offset-corrected gyroscope. This function must be called for every gyroscope sample at the configured sample rate.

  **Result:** Offset-corrected gyroscope in degrees per second.

  **Call shape [`FusionBiasUpdate`](../../docs/core_catalog/bindings/sensor.lm2#L597):**

  ```lm2
  sensor.fusion\FusionBiasUpdate(input_bias input_gyroscope)
  ```

  **C implementation:** [FusionBias.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-62)

  Source: [FusionBias.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.c&lang=en#line-54) · [FusionBias.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionBias.h&lang=en#line-51) · [LMX adapter: sensor.lm2:587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-587)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_59c9f5d3e31cdfd0).

  <a id="reading-method-capi_59c9f5d3e31cdfd0"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L739)

  Calculates magnetic heading.

  **Result:** Magnetic heading in degrees.

  **Call shape [`FusionCompass`](../../docs/core_catalog/bindings/sensor.lm2#L739):**

  ```lm2
  sensor.fusion\FusionCompass(input_accelerometer input_magnetometer input_convention)
  ```

  **C implementation:** [FusionCompass.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=en#line-23)

  Source: [FusionCompass.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.c&lang=en#line-16) · [FusionCompass.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionCompass.h&lang=en#line-19) · [LMX adapter: sensor.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-729)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6a728d8d6d52e9bc).

  <a id="reading-method-capi_6a728d8d6d52e9bc"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L710)

  Gyroscope and accelerometer sensor model.

  **Result:** Calibrated gyroscope or accelerometer.

  **Call shape [`FusionModelInertial`](../../docs/core_catalog/bindings/sensor.lm2#L710):**

  ```lm2
  sensor.fusion\FusionModelInertial(input_uncalibrated input_misalignment input_sensitivity input_offset)
  ```

  **Implementation in header:** [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-27) · [LMX adapter: sensor.lm2:698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-698)

  Source: [FusionModel.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-19) · [LMX adapter: sensor.lm2:698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-698) · [FusionModel.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-27) · [LMX adapter: sensor.lm2:698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-698)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_aa61c5d1e387690f).

  <a id="reading-method-capi_aa61c5d1e387690f"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L693)

  Magnetometer sensor model.

  **Result:** Calibrated magnetometer.

  **Call shape [`FusionModelMagnetic`](../../docs/core_catalog/bindings/sensor.lm2#L693):**

  ```lm2
  sensor.fusion\FusionModelMagnetic(input_uncalibrated input_softIronMatrix input_hardIronOffset)
  ```

  **Implementation in header:** [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-38) · [LMX adapter: sensor.lm2:682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-682)

  Source: [FusionModel.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-31) · [LMX adapter: sensor.lm2:682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-682) · [FusionModel.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionModel.h&lang=en#line-38) · [LMX adapter: sensor.lm2:682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-682)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4771c47c4edbc4f7).

  <a id="reading-method-capi_4771c47c4edbc4f7"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

<a id="purpose-math"></a>
## Vectors, matrices and quaternions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `q`, `m` | Three-component vectors, quaternions and 3 × 3 matrices in Fusion types. |
| `s`, `value`, `x` | Scalar multiplier or numeric-operation input. |
| `degrees`, `radians` | Angle in degrees/radians for explicit unit conversion. |

- [`sensor.FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L480)

  Returns the arc sine of a value. Out of range values are clamped to avoid a NaN result.

  **Result:** Arc sine of the value.

  **Call shape [`FusionArcSin`](../../docs/core_catalog/bindings/sensor.lm2#L480):**

  ```lm2
  sensor.fusion\FusionArcSin(input_value)
  ```

  **Implementation in header:** [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145) · [LMX adapter: sensor.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-473)

  Source: [FusionMath.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-139) · [LMX adapter: sensor.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-473) · [FusionMath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-145) · [LMX adapter: sensor.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-473)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b18000eeb1985988).

  <a id="reading-method-capi_b18000eeb1985988"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L458)

  Converts degrees to radians.

  **Result:** Radians.

  **LMX example:**

  ```lm2
  sensor.fusion\FusionDegreesToRadians(180.0)
  ```

  Expected result — `3.141592653589793`.

  **Call shape [`FusionDegreesToRadians`](../../docs/core_catalog/bindings/sensor.lm2#L458):**

  ```lm2
  sensor.fusion\FusionDegreesToRadians(input_degrees)
  ```

  **Implementation in header:** [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123) · [LMX adapter: sensor.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-451)

  Source: [FusionMath.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-118) · [LMX adapter: sensor.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-451) · [FusionMath.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-123) · [LMX adapter: sensor.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-451)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dfee8ba25a523c7d).

  <a id="reading-method-capi_dfee8ba25a523c7d"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L492)

  Calculates the reciprocal of the square root. See https://pizer.wordpress.com/2008/10/12/fast-inverse-square-root/

  **Result:** Reciprocal of the square root of x.

  **Call shape [`FusionFastInverseSqrt`](../../docs/core_catalog/bindings/sensor.lm2#L492):**

  ```lm2
  sensor.fusion\FusionFastInverseSqrt(input_x)
  ```

  **Implementation in header:** [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166) · [LMX adapter: sensor.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-484)

  Source: [FusionMath.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-160) · [LMX adapter: sensor.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-484) · [FusionMath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-166) · [LMX adapter: sensor.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_ec8de1bb8135359f).

  <a id="reading-method-capi_ec8de1bb8135359f"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L635)

  Returns the multiplication of a matrix and a vector: M * v.

  **Result:** Multiplication of a matrix and a vector.

  **Call shape [`FusionMatrixMultiply`](../../docs/core_catalog/bindings/sensor.lm2#L635):**

  ```lm2
  sensor.fusion\FusionMatrixMultiply(input_m input_v)
  ```

  **Implementation in header:** [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512) · [LMX adapter: sensor.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-626)

  Source: [FusionMath.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-506) · [LMX adapter: sensor.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-626) · [FusionMath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-512) · [LMX adapter: sensor.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-626)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_759132bf635fd23f).

  <a id="reading-method-capi_759132bf635fd23f"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L649)

  Returns a scaled matrix.

  **Result:** Scaled matrix.

  **Call shape [`FusionMatrixScale`](../../docs/core_catalog/bindings/sensor.lm2#L649):**

  ```lm2
  sensor.fusion\FusionMatrixScale(input_m input_s)
  ```

  **Implementation in header:** [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489) · [LMX adapter: sensor.lm2:640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-640)

  Source: [FusionMath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-483) · [LMX adapter: sensor.lm2:640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-640) · [FusionMath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-489) · [LMX adapter: sensor.lm2:640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-640)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_4d7830d7412f265f).

  <a id="reading-method-capi_4d7830d7412f265f"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L252)

  Returns the sum of two quaternions.

  **Result:** Sum of two quaternions.

  **Call shape [`FusionQuaternionAdd`](../../docs/core_catalog/bindings/sensor.lm2#L252):**

  ```lm2
  sensor.fusion\FusionQuaternionAdd(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  Source: [FusionMath.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-341) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244) · [FusionMath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-347) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b4c472f1e46a1b36).

  <a id="reading-method-capi_b4c472f1e46a1b36"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L260)

  Returns the Hadamard (element-wise) product.

  **Result:** Hadamard (element-wise) product.

  **Call shape [`FusionQuaternionHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L260):**

  ```lm2
  sensor.fusion\FusionQuaternionHadamard(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  Source: [FusionMath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-386) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244) · [FusionMath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-392) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_72c8501d62a919ac).

  <a id="reading-method-capi_72c8501d62a919ac"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L312)

  Returns the quaternion norm.

  **Result:** Quaternion norm.

  **Call shape [`FusionQuaternionNorm`](../../docs/core_catalog/bindings/sensor.lm2#L312):**

  ```lm2
  sensor.fusion\FusionQuaternionNorm(input_q)
  ```

  **Implementation in header:** [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  Source: [FusionMath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-458) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305) · [FusionMath.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-463) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_201b67b38aa81548).

  <a id="reading-method-capi_201b67b38aa81548"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L319)

  Returns the quaternion norm squared.

  **Result:** Quaternion norm squared.

  **Call shape [`FusionQuaternionNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L319):**

  ```lm2
  sensor.fusion\FusionQuaternionNormSquared(input_q)
  ```

  **Implementation in header:** [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  Source: [FusionMath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-449) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305) · [FusionMath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-454) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_75befd6da64c69ed).

  <a id="reading-method-capi_75befd6da64c69ed"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L301)

  Returns the normalised quaternion.

  **Result:** Normalised quaternion.

  **Call shape [`FusionQuaternionNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L301):**

  ```lm2
  sensor.fusion\FusionQuaternionNormalise(input_q)
  ```

  **Implementation in header:** [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472) · [LMX adapter: sensor.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-294)

  Source: [FusionMath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-467) · [LMX adapter: sensor.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-294) · [FusionMath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-472) · [LMX adapter: sensor.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_57cacfb8e74f78b1).

  <a id="reading-method-capi_57cacfb8e74f78b1"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L268)

  Returns the quaternion product: a * b.

  **Result:** Quaternion product.

  **Call shape [`FusionQuaternionProduct`](../../docs/core_catalog/bindings/sensor.lm2#L268):**

  ```lm2
  sensor.fusion\FusionQuaternionProduct(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  Source: [FusionMath.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-404) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244) · [FusionMath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-410) · [LMX adapter: sensor.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6ae9c3e734513099).

  <a id="reading-method-capi_6ae9c3e734513099"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L677)

  Returns a scaled quaternion.

  **Result:** Scaled quaternion.

  **Call shape [`FusionQuaternionScale`](../../docs/core_catalog/bindings/sensor.lm2#L677):**

  ```lm2
  sensor.fusion\FusionQuaternionScale(input_q input_s)
  ```

  **Implementation in header:** [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365) · [LMX adapter: sensor.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-668)

  Source: [FusionMath.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-359) · [LMX adapter: sensor.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-668) · [FusionMath.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-365) · [LMX adapter: sensor.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-668)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_9555842eeb11ffbf).

  <a id="reading-method-capi_9555842eeb11ffbf"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L326)

  Returns the sum of the elements.

  **Result:** Sum of the elements.

  **Call shape [`FusionQuaternionSum`](../../docs/core_catalog/bindings/sensor.lm2#L326):**

  ```lm2
  sensor.fusion\FusionQuaternionSum(input_q)
  ```

  **Implementation in header:** [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  Source: [FusionMath.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-377) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305) · [FusionMath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-382) · [LMX adapter: sensor.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-305)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2cf6f6c42310e9ac).

  <a id="reading-method-capi_2cf6f6c42310e9ac"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L279)

  Converts a quaternion to Euler angles.

  **Result:** Euler angles.

  **Call shape [`FusionQuaternionToEuler`](../../docs/core_catalog/bindings/sensor.lm2#L279):**

  ```lm2
  sensor.fusion\FusionQuaternionToEuler(input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
  Page 168.

  </details>

  **Implementation in header:** [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571) · [LMX adapter: sensor.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-272)

  Source: [FusionMath.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-562) · [LMX adapter: sensor.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-272) · [FusionMath.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-571) · [LMX adapter: sensor.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-272)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_03c4e193bdcaf6ff).

  <a id="reading-method-capi_03c4e193bdcaf6ff"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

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
          q :sensor.fusion\FusionQuaternion
          q\element\w := 0.7071067811865475
          q\element\x := 0
          q\element\y := 0
          q\element\z := 0.7071067811865475
          angles :sensor.fusion\FusionEuler sensor.FusionQuaternionToEuler(q)
          standard.assert(math.fabsf(angles\angle\roll) < 0.001)
          standard.assert(math.fabsf(angles\angle\pitch) < 0.001)
          standard.assert(math.fabsf(angles\angle\yaw - 90.0) < 0.001)
          standard.puts("roll = 0 deg; pitch = 0 deg; yaw = 90 deg")
          return: 0
  ```

  Roll and pitch are zero, and yaw is 90° within 0.001°. This conversion presents sensor orientation as familiar angles.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quaternion_heading.lm3&lang=en&ref=main#line-1)

- [`sensor.FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L290)

  Converts a quaternion to a rotation matrix.

  **Result:** Rotation matrix.

  **Call shape [`FusionQuaternionToMatrix`](../../docs/core_catalog/bindings/sensor.lm2#L290):**

  ```lm2
  sensor.fusion\FusionQuaternionToMatrix(input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Quaternions and Rotation Sequences by Jack B. Kuipers, ISBN 0-691-10298-8,
  Page 168. The matrix is the transpose of that shown in the book.

  </details>

  **Implementation in header:** [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539) · [LMX adapter: sensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-283)

  Source: [FusionMath.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-530) · [LMX adapter: sensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-283) · [FusionMath.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-539) · [LMX adapter: sensor.lm2:283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_e0e0ed3c0b0faf65).

  <a id="reading-method-capi_e0e0ed3c0b0faf65"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L663)

  Returns the quaternion-vector product: q * v. The vector is treated as a quaternion with w = 0.

  **Result:** Quaternion-vector product.

  **Call shape [`FusionQuaternionVectorProduct`](../../docs/core_catalog/bindings/sensor.lm2#L663):**

  ```lm2
  sensor.fusion\FusionQuaternionVectorProduct(input_q input_v)
  ```

  **Implementation in header:** [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433) · [LMX adapter: sensor.lm2:654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-654)

  Source: [FusionMath.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-426) · [LMX adapter: sensor.lm2:654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-654) · [FusionMath.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-433) · [LMX adapter: sensor.lm2:654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-654)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be35048c3fefb59e).

  <a id="reading-method-capi_be35048c3fefb59e"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L469)

  Converts radians to degrees.

  **Result:** Degrees.

  **Call shape [`FusionRadiansToDegrees`](../../docs/core_catalog/bindings/sensor.lm2#L469):**

  ```lm2
  sensor.fusion\FusionRadiansToDegrees(input_radians)
  ```

  **Implementation in header:** [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132) · [LMX adapter: sensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-462)

  Source: [FusionMath.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-127) · [LMX adapter: sensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-462) · [FusionMath.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-132) · [LMX adapter: sensor.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-462)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_35c7a1c25d1d4f6d).

  <a id="reading-method-capi_35c7a1c25d1d4f6d"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L351)

  Returns the sum of two vectors.

  **Result:** Sum of two vectors.

  **Call shape [`FusionVectorAdd`](../../docs/core_catalog/bindings/sensor.lm2#L351):**

  ```lm2
  sensor.fusion\FusionVectorAdd(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  Source: [FusionMath.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-203) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343) · [FusionMath.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-209) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c7ea014fad2437f9).

  <a id="reading-method-capi_c7ea014fad2437f9"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L359)

  Returns the cross product: a cross b.

  **Result:** Cross product.

  **Call shape [`FusionVectorCross`](../../docs/core_catalog/bindings/sensor.lm2#L359):**

  ```lm2
  sensor.fusion\FusionVectorCross(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  Source: [FusionMath.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-280) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343) · [FusionMath.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-286) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_7889087a92396a4d).

  <a id="reading-method-capi_7889087a92396a4d"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L387)

  Returns the dot product.

  **Result:** Dot product.

  **Call shape [`FusionVectorDot`](../../docs/core_catalog/bindings/sensor.lm2#L387):**

  ```lm2
  sensor.fusion\FusionVectorDot(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303) · [LMX adapter: sensor.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-379)

  Source: [FusionMath.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-297) · [LMX adapter: sensor.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-379) · [FusionMath.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-303) · [LMX adapter: sensor.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_b6b28cbf2b9567e5).

  <a id="reading-method-capi_b6b28cbf2b9567e5"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L399)

  Returns true if the vectors are equal.

  **Result:** True if the vectors are equal.

  **Call shape [`FusionVectorEqual`](../../docs/core_catalog/bindings/sensor.lm2#L399):**

  ```lm2
  sensor.fusion\FusionVectorEqual(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197) · [LMX adapter: sensor.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-391)

  Source: [FusionMath.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-191) · [LMX adapter: sensor.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-391) · [FusionMath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-197) · [LMX adapter: sensor.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-391)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_44f740c921eef6bc).

  <a id="reading-method-capi_44f740c921eef6bc"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L367)

  Returns the Hadamard (element-wise) product.

  **Result:** Hadamard (element-wise) product.

  **Call shape [`FusionVectorHadamard`](../../docs/core_catalog/bindings/sensor.lm2#L367):**

  ```lm2
  sensor.fusion\FusionVectorHadamard(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  Source: [FusionMath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-263) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343) · [FusionMath.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-269) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_20d9d586701c5734).

  <a id="reading-method-capi_20d9d586701c5734"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L446)

  Returns true if the vector is zero.

  **Result:** True if the vector is zero.

  **Call shape [`FusionVectorIsZero`](../../docs/core_catalog/bindings/sensor.lm2#L446):**

  ```lm2
  sensor.fusion\FusionVectorIsZero(input_v)
  ```

  <a id="worked-capi_dae2363464d74ddf"></a>
  **LMX example · `FusionVectorIsZero`**

  Record the answer from `FusionVectorIsZero` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool sensor.fusion\FusionVectorIsZero(v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187) · [LMX adapter: sensor.lm2:439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-439)

  Source: [FusionMath.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-182) · [LMX adapter: sensor.lm2:439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-439) · [FusionMath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-187) · [LMX adapter: sensor.lm2:439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-439)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dae2363464d74ddf).

  <a id="reading-method-capi_dae2363464d74ddf"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L421)

  Returns the vector magnitude.

  **Result:** Vector magnitude.

  **Call shape [`FusionVectorNorm`](../../docs/core_catalog/bindings/sensor.lm2#L421):**

  ```lm2
  sensor.fusion\FusionVectorNorm(input_v)
  ```

  **Implementation in header:** [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  Source: [FusionMath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-316) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414) · [FusionMath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-321) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a9bea39014c06d51).

  <a id="reading-method-capi_a9bea39014c06d51"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L428)

  Returns the vector magnitude squared.

  **Result:** Vector magnitude squared.

  **Call shape [`FusionVectorNormSquared`](../../docs/core_catalog/bindings/sensor.lm2#L428):**

  ```lm2
  sensor.fusion\FusionVectorNormSquared(input_v)
  ```

  **Implementation in header:** [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  Source: [FusionMath.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-307) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414) · [FusionMath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-312) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_a94df8d27e4f179c).

  <a id="reading-method-capi_a94df8d27e4f179c"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L410)

  Returns the normalised vector.

  **Result:** Normalised vector.

  **Call shape [`FusionVectorNormalise`](../../docs/core_catalog/bindings/sensor.lm2#L410):**

  ```lm2
  sensor.fusion\FusionVectorNormalise(input_v)
  ```

  **Implementation in header:** [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330) · [LMX adapter: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403)

  Source: [FusionMath.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-325) · [LMX adapter: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403) · [FusionMath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-330) · [LMX adapter: sensor.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_0b84d7006acb1d6e).

  <a id="reading-method-capi_0b84d7006acb1d6e"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L753)

  Returns a scaled vector.

  **Result:** Scaled vector.

  **Call shape [`FusionVectorScale`](../../docs/core_catalog/bindings/sensor.lm2#L753):**

  ```lm2
  sensor.fusion\FusionVectorScale(input_v input_s)
  ```

  **Implementation in header:** [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243) · [LMX adapter: sensor.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-744)

  Source: [FusionMath.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-237) · [LMX adapter: sensor.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-744) · [FusionMath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-243) · [LMX adapter: sensor.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_be8af8241c0f719e).

  <a id="reading-method-capi_be8af8241c0f719e"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L375)

  Returns the subtraction of two vectors: a - b.

  **Result:** Subtraction of two vectors.

  **Call shape [`FusionVectorSubtract`](../../docs/core_catalog/bindings/sensor.lm2#L375):**

  ```lm2
  sensor.fusion\FusionVectorSubtract(input_a input_b)
  ```

  **Implementation in header:** [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  Source: [FusionMath.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-220) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343) · [FusionMath.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-226) · [LMX adapter: sensor.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_76a3850b6af6b646).

  <a id="reading-method-capi_76a3850b6af6b646"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L435)

  Returns the sum of the elements.

  **Result:** Sum of the elements.

  **Call shape [`FusionVectorSum`](../../docs/core_catalog/bindings/sensor.lm2#L435):**

  ```lm2
  sensor.fusion\FusionVectorSum(input_v)
  ```

  **Implementation in header:** [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  Source: [FusionMath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-254) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414) · [FusionMath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionMath.h&lang=en#line-259) · [LMX adapter: sensor.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-414)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_c46b4c0d52f40eed).

  <a id="reading-method-capi_c46b4c0d52f40eed"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

<a id="example-capi_dfee8ba25a523c7d"></a>
### LMX example · `FusionDegreesToRadians`

A full turn is 360 degrees. Convert half a turn to radians and halve it again.

```lm2
QuarterTurn:
    return: float
    run:
        const: degrees :float 180.0
        halfTurn :float sensor.fusion\FusionDegreesToRadians(degrees)
        return: halfTurn / 2.0
```

The conversion gives π radians for 180 degrees. A quarter turn is about 1.571 radians.

[`FusionDegreesToRadians`](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_dfee8ba25a523c7d) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/control_extra_fusion.help.lm2#L54)

**Practical examples**

- [Heading from an orientation quaternion](../../docs/core_catalog/bindings/help/control_extra_fusion.md#scenario-more_science_quaternion_heading)

<a id="purpose-configuration"></a>
## Options and events

| Arguments | Meaning and use |
| --- | --- |
| `alignment`, `convention` | Sensor axis permutation/directions and coordinate convention; `ToString` functions return their names. |
| `sensor` | Three-component Fusion measurement vector; `FusionRemap` returns it with the selected axis permutation and signs. |

- [`sensor.FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L239)

  Returns a string representation of the earth axes convention.

  **Result:** String representation of the earth axes convention.

  **Call shape [`FusionConventionToString`](../../docs/core_catalog/bindings/sensor.lm2#L239):**

  ```lm2
  sensor.fusion\FusionConventionToString(input_convention)
  ```

  <a id="worked-capi_05764c99e17b0f39"></a>
  **LMX example · `FusionConventionToString`**

  Save the address returned by `FusionConventionToString` and check it before accessing the data.

  ```lm2
  const: address :@char sensor.fusion\FusionConventionToString(convention)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [FusionConvention.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=en#line-20)

  Source: [FusionConvention.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.c&lang=en#line-15) · [FusionConvention.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionConvention.h&lang=en#line-26) · [LMX adapter: sensor.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-232)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_05764c99e17b0f39).

  <a id="reading-method-capi_05764c99e17b0f39"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L724)

  Remaps the sensor axes to the body frame.

  **Result:** Sensor remapped to the body frame.

  **Call shape [`FusionRemap`](../../docs/core_catalog/bindings/sensor.lm2#L724):**

  ```lm2
  sensor.fusion\FusionRemap(input_sensor input_alignment)
  ```

  **Implementation in header:** [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-66) · [LMX adapter: sensor.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-715)

  Source: [FusionRemap.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-60) · [LMX adapter: sensor.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-715) · [FusionRemap.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-66) · [LMX adapter: sensor.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-715)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_2f13d24f58d1e3fa).

  <a id="reading-method-capi_2f13d24f58d1e3fa"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

- [`sensor.FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L338)

  Returns a string representation of the alignment.

  **Result:** String representation of the alignment.

  **Call shape [`FusionRemapAlignmentToString`](../../docs/core_catalog/bindings/sensor.lm2#L338):**

  ```lm2
  sensor.fusion\FusionRemapAlignmentToString(input_alignment)
  ```

  **C implementation:** [FusionRemap.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=en#line-20)

  Source: [FusionRemap.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.c&lang=en#line-15) · [FusionRemap.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffusion%2FFusion%2FFusionRemap.h&lang=en#line-55) · [LMX adapter: sensor.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsensor.lm2&lang=en#line-331)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_fusion.md#method-capi_6b842cf432c65c1e).

  <a id="reading-method-capi_6b842cf432c65c1e"></a>

  [Explore: How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en)

[All operator groups](../operators.en.md)
