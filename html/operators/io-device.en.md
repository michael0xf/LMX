# Devices

Devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `io\device`.

HID devices transmit buttons, axes and other values in reports: byte blocks with a device-defined format. Start by enumerating and opening a device, then receive input reports, send output reports, and read or change feature reports.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Reading](#purpose-reading)
- [Writing](#purpose-writing)
- [Opening, devices and options](#purpose-devices)

<a id="purpose-reading"></a>
## Reading

Reading returns data and the length actually received; handle end of input and errors according to the method result.

- `io\device\SDL_hid_get_input_report` — Get an input report from a HID device.
- `io\device\SDL_hid_get_report_descriptor` — Get a report descriptor from a HID device.
- `io\device\SDL_hid_read` — Read an Input report from a HID device.
- `io\device\SDL_hid_read_timeout` — Read an Input report from a HID device with timeout.

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

- `io\device\SDL_hid_send_feature_report`
- `io\device\SDL_hid_write` — Write an Output report to a HID device.

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

- `io\device\SDL_hid_ble_scan` — Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.
- `io\device\SDL_hid_close` — Close a HID device.
- `io\device\SDL_hid_device_change_count` — Check to see if devices may have been added or removed.
- `io\device\SDL_hid_enumerate` — Enumerate the HID Devices.
- `io\device\SDL_hid_exit` — Finalize the HIDAPI library.
- `io\device\SDL_hid_free_enumeration` — Free an enumeration linked list.
- `io\device\SDL_hid_get_device_info` — Get the device info from a HID device.
- `io\device\SDL_hid_get_feature_report` — Get a feature report from a HID device.
- `io\device\SDL_hid_get_indexed_string` — Get a string from a HID device, based on its string index.
- `io\device\SDL_hid_get_manufacturer_string` — Get The Manufacturer String from a HID device.
- `io\device\SDL_hid_get_product_string` — Get The Product String from a HID device.
- `io\device\SDL_hid_get_properties` — Get the properties associated with an SDL_hid_device.
- `io\device\SDL_hid_get_serial_number_string` — Get The Serial Number String from a HID device.
- `io\device\SDL_hid_init` — Initialize the HIDAPI library.
- `io\device\SDL_hid_open` — Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.
- `io\device\SDL_hid_open_path` — Open a HID device by its path name.
- `io\device\SDL_hid_set_nonblocking` — Set the device handle to be non-blocking.

[All operator groups](../operators.en.md)
