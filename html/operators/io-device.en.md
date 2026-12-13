# Devices

Devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\device`.

HID devices transmit buttons, axes and other values in reports: byte blocks with a device-defined format. Start by enumerating and opening a device, then receive input reports, send output reports, and read or change feature reports.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L5) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Reading](#purpose-reading)
- [Writing](#purpose-writing)
- [Opening, devices and options](#purpose-devices)

<a id="purpose-reading"></a>
## Reading

Reading returns data and the length actually received; handle end of input and errors according to the method result.

| Arguments | Purpose and use |
| --- | --- |
| `dev` | The HID device opened by SDL_hid_open/open_path. |
| `data`, `length` | An output buffer of length bytes. For get_input_report, first set the Report ID in data[0], including 0 for unnumbered reports; read receives the next input report. |
| `buf`, `buf_size` | The output report-descriptor buffer and its byte capacity. |
| `milliseconds` | The read_timeout limit in milliseconds; -1 selects a blocking wait. |

- [`io\device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L169)

  Get an input report from a HID device.

  **Result:** the number of bytes read plus one for the report ID (which is
  still in the first byte), or -1 on on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L169):**

  ```lm2
  io\device\sdl\hid_get_input_report(input_dev input_data input_length)
  ```

  <a id="worked-capi_52c8bc95baeec7cc"></a>
  **LMX example · `SDL_hid_get_input_report`**

  Compare the result of `hid_get_input_report` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := io\device\sdl\hid_get_input_report(dev data length)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Set the first byte of `data` to the Report ID of the report to be read.
  Make sure to allow space for this extra byte in `data`. Upon return, the
  first byte will still contain the Report ID, and the report data will start
  in data[1].

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1623)

  Source: [SDL_hidapi.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-441) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141) · [SDL_hidapi.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-462) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52c8bc95baeec7cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_input_report](https://wiki.libsdl.org/SDL3/SDL_hid_get_input_report) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L137)

  Get a report descriptor from a HID device.

  **Result:** the number of bytes actually copied or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L137):**

  ```lm2
  io\device\sdl\hid_get_report_descriptor(input_dev input_buf input_buf_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  User has to provide a preallocated buffer where descriptor will be copied
  to. The recommended size for a preallocated buffer is 4096 bytes.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1683)

  Source: [SDL_hidapi.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-540) · [LMX adapter: io.lm2:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-126) · [SDL_hidapi.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-554) · [LMX adapter: io.lm2:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02e93c1250e57912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_report_descriptor](https://wiki.libsdl.org/SDL3/SDL_hid_get_report_descriptor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L180)

  Read an Input report from a HID device.

  **Result:** the actual number of bytes read and -1 on failure; call
  SDL_GetError() for more information. If no packet was available to
  be read and the handle is in non-blocking mode, this function
  returns 0.

  **Call shape [`SDL_hid_read`](../../docs/core_catalog/bindings/io.lm2#L180):**

  ```lm2
  io\device\sdl\hid_read(input_dev input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Input reports are returned to the host through the INTERRUPT IN endpoint.
  The first byte will contain the Report number if the device uses numbered
  reports.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1595)

  Source: [SDL_hidapi.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-353) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141) · [SDL_hidapi.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-372) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0c71d80cac7b5db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_read](https://wiki.libsdl.org/SDL3/SDL_hid_read) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L200)

  Read an Input report from a HID device with timeout.

  **Result:** the actual number of bytes read and -1 on on failure; call
  SDL_GetError() for more information. If no packet was available to
  be read within the timeout period, this function returns 0.

  **Call shape [`SDL_hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L200):**

  ```lm2
  io\device\sdl\hid_read_timeout(input_dev input_data input_length input_milliseconds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Input reports are returned to the host through the INTERRUPT IN endpoint.
  The first byte will contain the Report number if the device uses numbered
  reports.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1588)

  Source: [SDL_hidapi.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-332) · [LMX adapter: io.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-185) · [SDL_hidapi.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-351) · [LMX adapter: io.lm2:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ba930e6a7821a3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_read_timeout](https://wiki.libsdl.org/SDL3/SDL_hid_read_timeout) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

| Arguments | Purpose and use |
| --- | --- |
| `dev` | The open destination HID device. |
| `data`, `length` | The input report and its byte size, including the Report ID in data[0]. Pass 0 as the first byte for an unnumbered report. |

- [`io\device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L80)

  Send a Feature report to the device.

  **Result:** the actual number of bytes written and -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L80):**

  ```lm2
  io\device\sdl\hid_send_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Feature reports are sent over the Control endpoint as a Set_Report
  transfer. The first byte of `data` must contain the Report ID. For devices
  which only support a single report, this must be set to 0x0. The remaining
  bytes contain the report data. Since the Report ID is mandatory, calls to
  SDL_hid_send_feature_report() will always contain one more byte than the
  report contains. For example, if a hid report is 16 bytes long, 17 bytes
  must be passed to SDL_hid_send_feature_report(): the Report ID (or 0x0, for
  devices which do not use numbered reports), followed by the report data (16
  bytes). In this example, the length passed in would be 17.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1609)

  Source: [SDL_hidapi.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-393) · [LMX adapter: io.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-69) · [SDL_hidapi.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-416) · [LMX adapter: io.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03559425693b43f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_send_feature_report](https://wiki.libsdl.org/SDL3/SDL_hid_send_feature_report) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L89)

  Write an Output report to a HID device.

  **Result:** the actual number of bytes written and -1 on on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_write`](../../docs/core_catalog/bindings/io.lm2#L89):**

  ```lm2
  io\device\sdl\hid_write(input_dev input_data input_length)
  ```

  <a id="worked-capi_8fbd36be6838c0d6"></a>
  **LMX example · `SDL_hid_write`**

  Compare the result of `hid_write` with a reference value `expected` of the same type.

  ```lm2
  int: observed := io\device\sdl\hid_write(dev data length), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  The first byte of `data` must contain the Report ID. For devices which only
  support a single report, this must be set to 0x0. The remaining bytes
  contain the report data. Since the Report ID is mandatory, calls to
  SDL_hid_write() will always contain one more byte than the report contains.
  For example, if a hid report is 16 bytes long, 17 bytes must be passed to
  SDL_hid_write(), the Report ID (or 0x0, for devices with a single report),
  followed by the report data (16 bytes). In this example, the length passed
  in would be 17.

  SDL_hid_write() will send the data on the first OUT endpoint, if one
  exists. If it does not, it will send the data through the Control Endpoint
  (Endpoint 0).

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1581)

  Source: [SDL_hidapi.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-305) · [LMX adapter: io.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-69) · [SDL_hidapi.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-330) · [LMX adapter: io.lm2:69](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fbd36be6838c0d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_write](https://wiki.libsdl.org/SDL3/SDL_hid_write) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

| Arguments | Purpose and use |
| --- | --- |
| `dev` | The open HID device to query, configure or close. |
| `vendor_id`, `product_id`, `serial_number`, `path` | Open selects VID/PID and an optional serial number; open_path uses a path. A zero VID/PID in enumerate disables that filter. |
| `devs` | The list returned by enumerate, passed to free_enumeration for release. |
| `data`, `length` | Get_feature_report fills a buffer of length bytes. Before the call, data[0] holds the Report ID or 0 for an unnumbered report. |
| `string_index`, `string`, `maxlen` | String_index selects a string descriptor; string is the output buffer, and maxlen its capacity in wchar_t elements. |
| `active`, `nonblock` | Active enables BLE device scanning; nonblock = 1 enables nonblocking reads on dev. |

Init/exit manage the HID subsystem without arguments; device_change_count returns the device-list change counter.

- [`io\device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L260)

  Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.

  **Call shape [`SDL_hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L260):**

  ```lm2
  io\device\sdl\hid_ble_scan(input_active)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1690)

  Source: [SDL_hidapi.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-556) · [LMX adapter: io.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-255) · [SDL_hidapi.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-563) · [LMX adapter: io.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb18ed571759d8b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_ble_scan](https://wiki.libsdl.org/SDL3/SDL_hid_ble_scan) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L312)

  Close a HID device.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_close`](../../docs/core_catalog/bindings/io.lm2#L312):**

  ```lm2
  io\device\sdl\hid_close(input_dev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1630)

  Source: [SDL_hidapi.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-464) · [LMX adapter: io.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-305) · [SDL_hidapi.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-473) · [LMX adapter: io.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4d54f4f91eefd37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_close](https://wiki.libsdl.org/SDL3/SDL_hid_close) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L272)

  Check to see if devices may have been added or removed.

  **Result:** a change counter that is incremented with each potential device
  change, or 0 if device change detection isn't available.

  **Call shape [`SDL_hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L272):**

  ```lm2
  io\device\sdl\hid_device_change_count()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Enumerating the HID devices is an expensive operation, so you can call this
  to see if there have been any system device changes since the last call to
  this function. A change in the counter returned doesn't necessarily mean
  that anything has changed, but you can call SDL_hid_enumerate() to get an
  updated device list.

  Calling this function for the first time may cause a thread or other system
  resource to be allocated to track device change notifications.

  since: This function is available since SDL 3.2.0.

  sa: SDL_hid_enumerate

  </details>

  **C implementation:** [SDL_hidapi.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1320)

  Source: [SDL_hidapi.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-194) · [LMX adapter: io.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-264) · [SDL_hidapi.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-213) · [LMX adapter: io.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dc3ac42d9858536).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_device_change_count](https://wiki.libsdl.org/SDL3/SDL_hid_device_change_count) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L349)

  Enumerate the HID Devices.

  **Result:** a pointer to a linked list of type SDL_hid_device_info, containing
  information about the HID devices attached to the system, or NULL
  in the case of failure. Free this linked list by calling
  SDL_hid_free_enumeration().

  **Call shape [`SDL_hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L349):**

  ```lm2
  io\device\sdl\hid_enumerate(input_vendor_id input_product_id)
  ```

  <a id="worked-capi_1951b67f3cebbbd8"></a>
  **LMX example · `SDL_hid_enumerate`**

  Save the address returned by `hid_enumerate` and check it before accessing the data.

  ```lm2
  @io\device\sdl\SDL_hid_device_info: address := io\device\sdl\hid_enumerate(vendor_id product_id)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a linked list of all the HID devices attached to the
  system which match vendor_id and product_id. If `vendor_id` is set to 0
  then any vendor matches. If `product_id` is set to 0 then any product
  matches. If `vendor_id` and `product_id` are both set to 0, then all HID
  devices will be returned.

  By default SDL will only enumerate controllers, to reduce risk of hanging
  or crashing on bad drivers, but SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS
  can be set to "0" to enumerate all HID devices.

  since: This function is available since SDL 3.2.0.

  sa: SDL_hid_device_change_count

  </details>

  **C implementation:** [SDL_hidapi.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1400)

  Source: [SDL_hidapi.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-215) · [LMX adapter: io.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-339) · [SDL_hidapi.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-241) · [LMX adapter: io.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-339)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1951b67f3cebbbd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_enumerate](https://wiki.libsdl.org/SDL3/SDL_hid_enumerate) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L282)

  Finalize the HIDAPI library.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_exit`](../../docs/core_catalog/bindings/io.lm2#L282):**

  ```lm2
  io\device\sdl\hid_exit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function frees all of the static data associated with HIDAPI. It
  should be called at the end of execution to avoid memory leaks.

  since: This function is available since SDL 3.2.0.

  sa: SDL_hid_init

  </details>

  **C implementation:** [SDL_hidapi.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1275)

  Source: [SDL_hidapi.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-179) · [LMX adapter: io.lm2:275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-275) · [SDL_hidapi.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-192) · [LMX adapter: io.lm2:275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3946230861bc0584).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_exit](https://wiki.libsdl.org/SDL3/SDL_hid_exit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L334)

  Free an enumeration linked list.

  **Call shape [`SDL_hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L334):**

  ```lm2
  io\device\sdl\hid_free_enumeration(input_devs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function frees a linked list created by SDL_hid_enumerate().

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1476)

  Source: [SDL_hidapi.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-243) · [LMX adapter: io.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-329) · [SDL_hidapi.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-253) · [LMX adapter: io.lm2:329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bf5a74159897a17).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_free_enumeration](https://wiki.libsdl.org/SDL3/SDL_hid_free_enumeration) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L324)

  Get the device info from a HID device.

  **Result:** a pointer to the SDL_hid_device_info for this hid_device or NULL
  on failure; call SDL_GetError() for more information. This struct
  is valid until the device is closed with SDL_hid_close().

  **Call shape [`SDL_hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L324):**

  ```lm2
  io\device\sdl\hid_get_device_info(input_dev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1668)

  Source: [SDL_hidapi.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-528) · [LMX adapter: io.lm2:316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-316) · [SDL_hidapi.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-538) · [LMX adapter: io.lm2:316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c51ea612764c4e66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_device_info](https://wiki.libsdl.org/SDL3/SDL_hid_get_device_info) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L156)

  Get a feature report from a HID device.

  **Result:** the number of bytes read plus one for the report ID (which is
  still in the first byte), or -1 on on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L156):**

  ```lm2
  io\device\sdl\hid_get_feature_report(input_dev input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the first byte of `data` to the Report ID of the report to be read.
  Make sure to allow space for this extra byte in `data`. Upon return, the
  first byte will still contain the Report ID, and the report data will start
  in data[1].

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1616)

  Source: [SDL_hidapi.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-418) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141) · [SDL_hidapi.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-439) · [LMX adapter: io.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efc010c3e4ba20dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_feature_report](https://wiki.libsdl.org/SDL3/SDL_hid_get_feature_report) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L121)

  Get a string from a HID device, based on its string index.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L121):**

  ```lm2
  io\device\sdl\hid_get_indexed_string(input_dev input_string_index input_string input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1661)

  Source: [SDL_hidapi.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-514) · [LMX adapter: io.lm2:108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-108) · [SDL_hidapi.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-526) · [LMX adapter: io.lm2:108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97adcbe6ce69b39b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_indexed_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_indexed_string) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L216)

  Get The Manufacturer String from a HID device.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L216):**

  ```lm2
  io\device\sdl\hid_get_manufacturer_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1640)

  Source: [SDL_hidapi.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-475) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205) · [SDL_hidapi.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-486) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b67b2a31ff5a56a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_manufacturer_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_manufacturer_string) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L225)

  Get The Product String from a HID device.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L225):**

  ```lm2
  io\device\sdl\hid_get_product_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1647)

  Source: [SDL_hidapi.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-488) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205) · [SDL_hidapi.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-499) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57f8d82559a34ec9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_product_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_product_string) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L301)

  Get the properties associated with an SDL_hid_device.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L301):**

  ```lm2
  io\device\sdl\hid_get_properties(input_dev)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_HIDAPI_LIBUSB_DEVICE_HANDLE_POINTER`: the libusb_device_handle
  associated with the device, if it was opened using libusb.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1571)

  Source: [SDL_hidapi.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-287) · [LMX adapter: io.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-294) · [SDL_hidapi.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-301) · [LMX adapter: io.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290fb28b0b8e66cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_properties](https://wiki.libsdl.org/SDL3/SDL_hid_get_properties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L234)

  Get The Serial Number String from a HID device.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L234):**

  ```lm2
  io\device\sdl\hid_get_serial_number_string(input_dev input_string input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1654)

  Source: [SDL_hidapi.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-501) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205) · [SDL_hidapi.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-512) · [LMX adapter: io.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a2aded1b6ed32a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_get_serial_number_string](https://wiki.libsdl.org/SDL3/SDL_hid_get_serial_number_string) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L289)

  Initialize the HIDAPI library.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_init`](../../docs/core_catalog/bindings/io.lm2#L289):**

  ```lm2
  io\device\sdl\hid_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function initializes the HIDAPI library. Calling it is not strictly
  necessary, as it will be called automatically by SDL_hid_enumerate() and
  any of the SDL_hid_open_*() functions if it is needed. This function should
  be called at the beginning of execution however, if there is a chance of
  HIDAPI handles being opened by different threads simultaneously.

  Each call to this function should have a matching call to SDL_hid_exit()

  since: This function is available since SDL 3.2.0.

  sa: SDL_hid_exit

  </details>

  **C implementation:** [SDL_hidapi.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1205)

  Source: [SDL_hidapi.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-159) · [LMX adapter: io.lm2:275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-275) · [SDL_hidapi.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-177) · [LMX adapter: io.lm2:275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58d415123058211b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_init](https://wiki.libsdl.org/SDL3/SDL_hid_init) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L250)

  Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.

  **Result:** a pointer to a SDL_hid_device object on success or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_hid_open`](../../docs/core_catalog/bindings/io.lm2#L250):**

  ```lm2
  io\device\sdl\hid_open(input_vendor_id input_product_id input_serial_number)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `serial_number` is NULL, the first device with the specified VID and PID
  is opened.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1489)

  Source: [SDL_hidapi.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-255) · [LMX adapter: io.lm2:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-239) · [SDL_hidapi.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-271) · [LMX adapter: io.lm2:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-239)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66a104d18d2902a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_open](https://wiki.libsdl.org/SDL3/SDL_hid_open) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L64)

  Open a HID device by its path name.

  **Result:** a pointer to a SDL_hid_device object on success or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L64):**

  ```lm2
  io\device\sdl\hid_open_path(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The path name be determined by calling SDL_hid_enumerate(), or a
  platform-specific path name can be used (eg: /dev/hidraw0 on Linux).

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1530)

  Source: [SDL_hidapi.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-273) · [LMX adapter: io.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-56) · [SDL_hidapi.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-285) · [LMX adapter: io.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08eac81d3fb4233d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_open_path](https://wiki.libsdl.org/SDL3/SDL_hid_open_path) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L103)

  Set the device handle to be non-blocking.

  **Result:** 0 on success or a negative error code on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L103):**

  ```lm2
  io\device\sdl\hid_set_nonblocking(input_dev input_nonblock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In non-blocking mode calls to SDL_hid_read() will return immediately with a
  value of 0 if there is no data to be read. In blocking mode, SDL_hid_read()
  will wait (block) until there is data to read before returning.

  Nonblocking can be turned on and off at any time.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_hidapi.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhidapi%2FSDL_hidapi.c&lang=en#line-1602)

  Source: [SDL_hidapi.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-374) · [LMX adapter: io.lm2:94](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-94) · [SDL_hidapi.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_hidapi.h&lang=en#line-391) · [LMX adapter: io.lm2:94](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eed71aaba108679e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_hid_set_nonblocking](https://wiki.libsdl.org/SDL3/SDL_hid_set_nonblocking) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
