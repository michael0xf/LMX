# Devices

Devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `io\device`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Reading](#purpose-reading)
- [Writing](#purpose-writing)
- [Opening, devices and options](#purpose-devices)

<a id="purpose-reading"></a>
## Reading

- [`io\device\SDL_hid_get_input_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6245) — Get an input report from a HID device.
- [`io\device\SDL_hid_get_report_descriptor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6249) — Get a report descriptor from a HID device.
- [`io\device\SDL_hid_read`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6254) — Read an Input report from a HID device.
- [`io\device\SDL_hid_read_timeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6255) — Read an Input report from a HID device with timeout.

<a id="purpose-writing"></a>
## Writing

- [`io\device\SDL_hid_send_feature_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6256)
- [`io\device\SDL_hid_write`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6258) — Write an Output report to a HID device.

<a id="purpose-devices"></a>
## Opening, devices and options

- [`io\device\SDL_hid_ble_scan`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6236) — Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.
- [`io\device\SDL_hid_close`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6237) — Close a HID device.
- [`io\device\SDL_hid_device_change_count`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6238) — Check to see if devices may have been added or removed.
- [`io\device\SDL_hid_enumerate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6239) — Enumerate the HID Devices.
- [`io\device\SDL_hid_exit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6240) — Finalize the HIDAPI library.
- [`io\device\SDL_hid_free_enumeration`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6241) — Free an enumeration linked list.
- [`io\device\SDL_hid_get_device_info`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6242) — Get the device info from a HID device.
- [`io\device\SDL_hid_get_feature_report`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6243) — Get a feature report from a HID device.
- [`io\device\SDL_hid_get_indexed_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6244) — Get a string from a HID device, based on its string index.
- [`io\device\SDL_hid_get_manufacturer_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6246) — Get The Manufacturer String from a HID device.
- [`io\device\SDL_hid_get_product_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6247) — Get The Product String from a HID device.
- [`io\device\SDL_hid_get_properties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6248) — Get the properties associated with an SDL_hid_device.
- [`io\device\SDL_hid_get_serial_number_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6250) — Get The Serial Number String from a HID device.
- [`io\device\SDL_hid_init`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6251) — Initialize the HIDAPI library.
- [`io\device\SDL_hid_open`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6252) — Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number.
- [`io\device\SDL_hid_open_path`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6253) — Open a HID device by its path name.
- [`io\device\SDL_hid_set_nonblocking`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6257) — Set the device handle to be non-blocking.

[All operator groups](../operators.en.md)
