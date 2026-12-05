# Devices

[All operator groups](../operators.en.md)

Group: `io\device`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`io\device\SDL_hid_ble_scan`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L563) | Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers. `extern SDL_DECLSPEC void SDLCALL SDL_hid_ble_scan ( bool active )` |
| [`io\device\SDL_hid_close`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L473) | Close a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_close ( SDL_hid_device * dev )` |
| [`io\device\SDL_hid_device_change_count`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L213) | Check to see if devices may have been added or removed. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_hid_device_change_count ( void )` |
| [`io\device\SDL_hid_enumerate`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L241) | Enumerate the HID Devices. `extern SDL_DECLSPEC SDL_hid_device_info * SDLCALL SDL_hid_enumerate ( unsigned short vendor_id , unsigned short product_id )` |
| [`io\device\SDL_hid_exit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L192) | Finalize the HIDAPI library. `extern SDL_DECLSPEC int SDLCALL SDL_hid_exit ( void )` |
| [`io\device\SDL_hid_free_enumeration`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L253) | Free an enumeration linked list. `extern SDL_DECLSPEC void SDLCALL SDL_hid_free_enumeration ( SDL_hid_device_info * devs )` |
| [`io\device\SDL_hid_get_device_info`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L538) | Get the device info from a HID device. `extern SDL_DECLSPEC SDL_hid_device_info * SDLCALL SDL_hid_get_device_info ( SDL_hid_device * dev )` |
| [`io\device\SDL_hid_get_feature_report`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L439) | Get a feature report from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_feature_report ( SDL_hid_device * dev , unsigned char * data , size_t length )` |
| [`io\device\SDL_hid_get_indexed_string`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L526) | Get a string from a HID device, based on its string index. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_indexed_string ( SDL_hid_device * dev , int string_index , wchar_t * string , size_t maxlen )` |
| [`io\device\SDL_hid_get_input_report`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L462) | Get an input report from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_input_report ( SDL_hid_device * dev , unsigned char * data , size_t length )` |
| [`io\device\SDL_hid_get_manufacturer_string`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L486) | Get The Manufacturer String from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_manufacturer_string ( SDL_hid_device * dev , wchar_t * string , size_t maxlen )` |
| [`io\device\SDL_hid_get_product_string`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L499) | Get The Product String from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_product_string ( SDL_hid_device * dev , wchar_t * string , size_t maxlen )` |
| [`io\device\SDL_hid_get_properties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L301) | Get the properties associated with an SDL\_hid\_device. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_hid_get_properties ( SDL_hid_device * dev )` |
| [`io\device\SDL_hid_get_report_descriptor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L554) | Get a report descriptor from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_report_descriptor ( SDL_hid_device * dev , unsigned char * buf , size_t buf_size )` |
| [`io\device\SDL_hid_get_serial_number_string`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L512) | Get The Serial Number String from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_get_serial_number_string ( SDL_hid_device * dev , wchar_t * string , size_t maxlen )` |
| [`io\device\SDL_hid_init`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L177) | Initialize the HIDAPI library. `extern SDL_DECLSPEC int SDLCALL SDL_hid_init ( void )` |
| [`io\device\SDL_hid_open`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L271) | Open a HID device using a Vendor ID (VID), Product ID (PID) and optionally a serial number. `extern SDL_DECLSPEC SDL_hid_device * SDLCALL SDL_hid_open ( unsigned short vendor_id , unsigned short product_id , const wchar_t * serial_number )` |
| [`io\device\SDL_hid_open_path`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L285) | Open a HID device by its path name. `extern SDL_DECLSPEC SDL_hid_device * SDLCALL SDL_hid_open_path ( const char * path )` |
| [`io\device\SDL_hid_read`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L372) | Read an Input report from a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_read ( SDL_hid_device * dev , unsigned char * data , size_t length )` |
| [`io\device\SDL_hid_read_timeout`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L351) | Read an Input report from a HID device with timeout. `extern SDL_DECLSPEC int SDLCALL SDL_hid_read_timeout ( SDL_hid_device * dev , unsigned char * data , size_t length , int milliseconds )` |
| [`io\device\SDL_hid_send_feature_report`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L416) | `extern SDL_DECLSPEC int SDLCALL SDL_hid_send_feature_report ( SDL_hid_device * dev , const unsigned char * data , size_t length )` |
| [`io\device\SDL_hid_set_nonblocking`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L391) | Set the device handle to be non-blocking. `extern SDL_DECLSPEC int SDLCALL SDL_hid_set_nonblocking ( SDL_hid_device * dev , int nonblock )` |
| [`io\device\SDL_hid_write`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_hidapi.h#L330) | Write an Output report to a HID device. `extern SDL_DECLSPEC int SDLCALL SDL_hid_write ( SDL_hid_device * dev , const unsigned char * data , size_t length )` |

[All operator groups](../operators.en.md)
