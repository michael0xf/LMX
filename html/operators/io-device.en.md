# Devices

Devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\device`.

HID devices transmit buttons, axes and other values in reports: byte blocks with a device-defined format. Start by enumerating and opening a device, then receive input reports, send output reports, and read or change feature reports.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L12) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\device\hid_get_input_report`](../../docs/core_catalog/bindings/io.lm2#L456) — Get an input report from a HID device.
- [`io\device\hid_get_report_descriptor`](../../docs/core_catalog/bindings/io.lm2#L460) — Get a report descriptor from a HID device.
- [`io\device\hid_read`](../../docs/core_catalog/bindings/io.lm2#L465) — Read an Input report from a HID device.
- [`io\device\hid_read_timeout`](../../docs/core_catalog/bindings/io.lm2#L466) — Read an Input report from a HID device with timeout.

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

| Arguments | Purpose and use |
| --- | --- |
| `dev` | The open destination HID device. |
| `data`, `length` | The input report and its byte size, including the Report ID in data[0]. Pass 0 as the first byte for an unnumbered report. |

- [`io\device\hid_send_feature_report`](../../docs/core_catalog/bindings/io.lm2#L467)
- [`io\device\hid_write`](../../docs/core_catalog/bindings/io.lm2#L469) — Write an Output report to a HID device.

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

- [`io\device\hid_ble_scan`](../../docs/core_catalog/bindings/io.lm2#L447) — Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.
- [`io\device\hid_close`](../../docs/core_catalog/bindings/io.lm2#L448) — Close a HID device.
- [`io\device\hid_device_change_count`](../../docs/core_catalog/bindings/io.lm2#L449) — Check to see if devices may have been added or removed.
- [`io\device\hid_enumerate`](../../docs/core_catalog/bindings/io.lm2#L450) — Enumerate the HID Devices.
- [`io\device\hid_exit`](../../docs/core_catalog/bindings/io.lm2#L451) — Finalize the HIDAPI library.
- [`io\device\hid_free_enumeration`](../../docs/core_catalog/bindings/io.lm2#L452) — Free an enumeration linked list.
- [`io\device\hid_get_device_info`](../../docs/core_catalog/bindings/io.lm2#L453) — Get the device info from a HID device.
- [`io\device\hid_get_feature_report`](../../docs/core_catalog/bindings/io.lm2#L454) — Get a feature report from a HID device.
- [`io\device\hid_get_indexed_string`](../../docs/core_catalog/bindings/io.lm2#L455) — Get a string from a HID device, based on its string index.
- [`io\device\hid_get_manufacturer_string`](../../docs/core_catalog/bindings/io.lm2#L457) — Get The Manufacturer String from a HID device.
- [`io\device\hid_get_product_string`](../../docs/core_catalog/bindings/io.lm2#L458) — Get The Product String from a HID device.
- [`io\device\hid_get_properties`](../../docs/core_catalog/bindings/io.lm2#L459) — Get the properties associated with an SDL_hid_device.
- [`io\device\hid_get_serial_number_string`](../../docs/core_catalog/bindings/io.lm2#L461) — Get The Serial Number String from a HID device.
- [`io\device\hid_init`](../../docs/core_catalog/bindings/io.lm2#L462) — Initialize the HIDAPI library.
- [`io\device\hid_open`](../../docs/core_catalog/bindings/io.lm2#L463) — Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.
- [`io\device\hid_open_path`](../../docs/core_catalog/bindings/io.lm2#L464) — Open a HID device by its path name.
- [`io\device\hid_set_nonblocking`](../../docs/core_catalog/bindings/io.lm2#L468) — Set the device handle to be non-blocking.

[All operator groups](../operators.en.md)
