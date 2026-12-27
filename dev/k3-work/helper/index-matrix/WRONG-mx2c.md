# Index matrix, second batch: the WRONG rows

Rows: 90; right: 75; WRONG: 15.

## mx_local_at_addrs_write_text_zero

Expected: REFUSE. Holder local, pointer @, target addrs, act write_text, index zero.
Observed: TCC /tmp/k3-coder-mx2/out/mx_local_at_addrs_write_text_zero/product/lmx.c:165611: error: 'n' undeclared. (C does not build)

## mx_local_lmx_Nested_write_int_zero

Expected: REFUSE. Holder local, pointer lmx, target Nested, act write_int, index zero.
Observed: PASS. (silent accept: ran and returned 0)

## mx_local_lmx_ints_write_double_last

Expected: REFUSE. Holder local, pointer lmx, target ints, act write_double, index last.
Observed: TCC /tmp/k3-coder-mx2/out/mx_local_lmx_ints_write_double_last/product/lmx.c:165604: error: cannot convert 'long double' to 'void *'. (C does not build)

## mx_local_lmx_doubles_write_address_last

Expected: REFUSE. Holder local, pointer lmx, target doubles, act write_address, index last.
Observed: PASS. (silent accept: ran and returned 0)

## mx_local_lmx_chars_write_text_minus1

Expected: REFUSE. Holder local, pointer lmx, target chars, act write_text, index minus1.
Observed: PASS. (silent accept: ran and returned 0)

## mx_local_lmx_grid_write_int_last

Expected: REFUSE. Holder local, pointer lmx, target grid, act write_int, index last.
Observed: PASS. (silent accept: ran and returned 0)

## mx_input_at_addrs_write_address_minus1

Expected: REFUSE. Holder input, pointer @, target addrs, act write_address, index minus1.
Observed: TCC /tmp/k3-coder-mx2/out/mx_input_at_addrs_write_address_minus1/product/lmx.c:165613: error: 'n' undeclared. (C does not build)

## mx_input_at_links_write_text_zero

Expected: REFUSE. Holder input, pointer @, target links, act write_text, index zero.
Observed: PASS. (silent accept: ran and returned 0)

## mx_input_at_scalar_beyond_last

Expected: REFUSE. Holder input, pointer @, target scalar, act beyond, index last.
Observed: FAIL exit 139, expected 0. (exit 139 with nothing said: a fall without words)

## mx_input_lmx_Plain_write_double_zero

Expected: REFUSE. Holder input, pointer lmx, target Plain, act write_double, index zero.
Observed: TCC /tmp/k3-coder-mx2/out/mx_input_lmx_Plain_write_double_zero/product/lmx.c:165594: error: cannot convert 'long double' to 'void *'. (C does not build)

## mx_input_lmx_ints_write_text_minus1

Expected: REFUSE. Holder input, pointer lmx, target ints, act write_text, index minus1.
Observed: PASS. (silent accept: ran and returned 0)

## mx_input_lmx_links_write_int_zero

Expected: REFUSE. Holder input, pointer lmx, target links, act write_int, index zero.
Observed: PASS. (silent accept: ran and returned 0)

## mx_input_lmx_grid_write_address_zero

Expected: REFUSE. Holder input, pointer lmx, target grid, act write_address, index zero.
Observed: PASS. (silent accept: ran and returned 0)

## mx_input_lmx_null_write_address_zero

Expected: REFUSE. Holder input, pointer lmx, target null, act write_address, index zero.
Observed: FAIL exit 139, expected 0. (exit 139 with nothing said: a fall without words)

## mx_input_atModel_Plain_write_text_zero

Expected: REFUSE. Holder input, pointer @Model, target Plain, act write_text, index zero.
Observed: PASS. (silent accept: ran and returned 0)

