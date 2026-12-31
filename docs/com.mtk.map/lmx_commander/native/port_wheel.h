#ifndef NC_PORT_WHEEL_H
#define NC_PORT_WHEEL_H
/* Host adapters report positive up. NcWindow and NcList own scrolling,
   including the distinction between moving the viewport and the cursor. */
static inline int nc_wheel_key(int delta) {
    return delta>0 ? 1203 : delta<0 ? 1204 : 0;
}
#endif
