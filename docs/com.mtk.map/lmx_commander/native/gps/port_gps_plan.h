#ifndef NC_GPS_PLAN_H
#define NC_GPS_PLAN_H
/* Typed arrays in the panel owner. Physical row indices stay stable.
 * Derived columns are formatted on demand into three reusable buffers. */
typedef struct {
    double lat, lon, elevation, utc, step, path, kmh;
    int previous, segment, position;
} NcGpsMetric;
typedef struct {
    char *flags;
    int slot, offset, used, cursor, version;
} NcGpsUndo;
typedef struct { char number[64]; } NcGpsDigits;
#endif
